
import psycopg2
from contextlib import contextmanager
from .logging_setup import setup_logger
from psycopg2.extras import RealDictCursor


logger = setup_logger('db_helper')

@contextmanager
def get_cursor(commit=False):
    conn = psycopg2.connect(
    dbname="resume_challenge",
    user ="postgres",
    password="Soundarya89$",
    host="localhost",  # or your host/IP
    port="5432"         # default PostgreSQL port
)

    cursor = conn.cursor(cursor_factory=RealDictCursor)
    try:
        yield cursor
        if commit:
            conn.commit()
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        cursor.close()
        conn.close()
    


def fetch_top5_aqi_value():
    logger.info(f"ffetch_top5_aqi_value")
    with get_cursor() as cursor:
        cursor.execute("SELECT area, AVG(aqi_value) AS avg_aqi FROM aqi GROUP BY area ORDER BY avg_aqi DESC LIMIT 5;")
        top_5 = cursor.fetchall()
        return top_5


def fetch_bottom_5_aqi_value():
    logger.info(f"ffetch_top5_aqi_value")
    with get_cursor() as cursor:
        cursor.execute("SELECT area, AVG(aqi_value) AS avg_aqi FROM aqi GROUP BY area ORDER BY avg_aqi ASC LIMIT 5;")
        bottom_5 = cursor.fetchall()
        return bottom_5


def get_top_bottom_pollutants():
    pollutant_south_state = """
    WITH filtered_data AS (
    SELECT *
    FROM aqi
    WHERE date BETWEEN '2022-01-01' AND '2025-05-31'
      AND state IN ('Tamil Nadu', 'Telangana', 'Kerala', 'Andhra Pradesh', 'Karnataka')
    ),

    pollutant_counts AS (
        SELECT 
            state,
            prominent_pollutants,
            COUNT(*) AS count
        FROM filtered_data
        GROUP BY state, prominent_pollutants
    ),

    ranked_top AS (
        SELECT *,
            ROW_NUMBER() OVER (PARTITION BY state ORDER BY count DESC) AS top_rank
        FROM pollutant_counts
    ),

    ranked_bottom AS (
        SELECT *,
            ROW_NUMBER() OVER (PARTITION BY state ORDER BY count ASC) AS bottom_rank
        FROM pollutant_counts
    ),

    top_2 AS (
        SELECT state, prominent_pollutants, count, 'top' AS rank_type
        FROM ranked_top
        WHERE top_rank <= 2
    ),

    bottom_2 AS (
        SELECT state, prominent_pollutants, count, 'bottom' AS rank_type
        FROM ranked_bottom
        WHERE bottom_rank <= 2
    )

    SELECT * FROM top_2
    UNION ALL
    SELECT * FROM bottom_2
    ORDER BY state, rank_type, count DESC;
    """
    with get_cursor() as cursor:
        cursor.execute(pollutant_south_state)
        results = cursor.fetchall()
        return results
        
        
def fetch_weekend_avg_aqi_metros():
    logger.info("Fetching weekend average AQI for metro cities (May 2024 to May 2025)")
    query = """
SELECT
    area,
    ROUND(AVG(CASE WHEN EXTRACT(DOW FROM date) IN (1,2,3,4,5) THEN aqi_value END), 2) AS weekday_avg_aqi,
    ROUND(AVG(CASE WHEN EXTRACT(DOW FROM date) IN (0,6) THEN aqi_value END), 2) AS weekend_avg_aqi
FROM aqi
WHERE 
    area IN ('Delhi', 'Mumbai', 'Chennai', 'Kolkata', 'Bengaluru', 'Hyderabad', 'Ahmedabad', 'Pune')
    AND date BETWEEN '2024-05-01' AND '2025-05-31'
GROUP BY area
ORDER BY area;"""
    
    with get_cursor() as cursor:
        cursor.execute(query)
        results = cursor.fetchall()
        return results


def fetch_worst_aqi_months_top_states():
    logger.info("Fetching worst AQI months for top 10 states by distinct AQI areas")
    query = """
WITH state_area_counts AS (
    SELECT state, COUNT(DISTINCT area) AS area_count
    FROM aqi
    GROUP BY state
    ORDER BY area_count DESC
    LIMIT 10
),
monthly_avg AS (
    SELECT 
        aqi.state,
        TO_CHAR(date, 'Month') AS month_name,
        TO_CHAR(date, 'MM') AS month_num,
        AVG(aqi_value) AS consistent_avg_aqi
    FROM aqi
    JOIN state_area_counts ON aqi.state = state_area_counts.state
    GROUP BY aqi.state, TO_CHAR(date, 'Month'), TO_CHAR(date, 'MM')
),
ranked_months AS (
    SELECT *,
           RANK() OVER (PARTITION BY state ORDER BY consistent_avg_aqi DESC) AS rnk
    FROM monthly_avg
)
SELECT state, month_name, consistent_avg_aqi
FROM ranked_months
WHERE rnk = 1
ORDER BY consistent_avg_aqi DESC;


    """
    with get_cursor() as cursor:
        cursor.execute(query)
        return cursor.fetchall()
    

def fetch_air_quality_status_bengaluru():
    logger.info("Fetching air quality status counts for Bengaluru from Mar to May 2025")
    query = """
    WITH all_days AS (
    SELECT generate_series('2025-03-01'::date, '2025-05-31'::date, '1 day') AS day
),
daily_avg AS (
    SELECT
        date::date AS day,
        AVG(aqi_value) AS avg_aqi
    FROM aqi
    WHERE area = 'Bengaluru'
      AND date >= '2025-03-01'
      AND date <= '2025-05-31'
    GROUP BY date::date
),
mean_aqi AS (
    SELECT AVG(avg_aqi) AS mean_val
    FROM daily_avg
)
SELECT
    CASE
        WHEN COALESCE(daily_avg.avg_aqi, mean_aqi.mean_val) <= 50 THEN 'Good'
        WHEN COALESCE(daily_avg.avg_aqi, mean_aqi.mean_val) <= 100 THEN 'Satisfactory'
        WHEN COALESCE(daily_avg.avg_aqi, mean_aqi.mean_val) <= 200 THEN 'Moderate'
        WHEN COALESCE(daily_avg.avg_aqi, mean_aqi.mean_val) <= 300 THEN 'Poor'
        WHEN COALESCE(daily_avg.avg_aqi, mean_aqi.mean_val) <= 400 THEN 'Very Poor'
        ELSE 'Severe'
    END AS air_quality_status,
    COUNT(*) AS day_count
FROM all_days
LEFT JOIN daily_avg USING(day)
CROSS JOIN mean_aqi
GROUP BY air_quality_status
ORDER BY day_count DESC;"""
    with get_cursor() as cursor:
        cursor.execute(query)
        return cursor.fetchall()

def fetch_top_diseases_with_aqi():
    logger.info("Fetching top 2 diseases per state with average AQI (last 3 years)")
    query = """
        WITH idsp_3y AS (
            SELECT state, disease_illness_name, cases, reporting_date
            FROM idsp
            WHERE reporting_date>= CURRENT_DATE - INTERVAL '3 years'
        ),
        aqi_3y AS (
            SELECT state, date, aqi_value
            FROM aqi
            WHERE date >= CURRENT_DATE - INTERVAL '3 years'
        ),
        merged AS (
            SELECT 
                i.state,
                i.disease_illness_name,
                i.cases,
                i.reporting_date,
                a.aqi_value
            FROM idsp_3y i
            LEFT JOIN aqi_3y a
                ON i.state = a.state 
                AND DATE_TRUNC('month', i.reporting_date) = DATE_TRUNC('month', a.date)
        ),
        agg_disease_state AS (
            SELECT 
                state,
                disease_illness_name,
                SUM(cases) AS total_cases,
                ROUND(AVG(aqi_value), 2) AS avg_aqi
            FROM merged
            GROUP BY state, disease_illness_name
        ),
        ranked AS (
            SELECT *,
                   RANK() OVER (PARTITION BY state ORDER BY total_cases DESC) AS rnk
            FROM agg_disease_state
        )
        SELECT state, disease_illness_name, total_cases, avg_aqi
        FROM ranked
        WHERE rnk <= 2
        ORDER BY state, total_cases DESC;
    """
    with get_cursor() as cursor:
        cursor.execute(query)
        return cursor.fetchall()


def compare_ev_adoption_and_aqi():
    logger.info("Comparing AQI of top 5 EV-adopting states with other states.")
    
    query = """
    WITH ranked AS (
    SELECT
        state,
        AVG(avg_aqi) AS avg_aqi,
        SUM(ev_count) AS ev_count,
        RANK() OVER (ORDER BY SUM(ev_count) DESC) AS rnk
    FROM ev_data
    GROUP BY state
),
top5 AS (
    SELECT * FROM ranked WHERE rnk <= 5
),
other_states AS (
    SELECT * FROM ranked WHERE rnk > 5
)
SELECT jsonb_build_object(
    'data', jsonb_agg(row_data)
)
FROM (
    -- Row 1: Top 5 EV States (aggregated)
    SELECT jsonb_build_object(
        'category', 'Top 5 EV States',
        'state', NULL,
        'avg_aqi', ROUND(AVG(avg_aqi)::numeric, 2),
        'ev_count', NULL,
        'sort_order', 1
    ) AS row_data
    FROM top5

    UNION ALL

    -- Row 2: Other States (aggregated)
    SELECT jsonb_build_object(
        'category', 'Other States',
        'state', NULL,
        'avg_aqi', ROUND(AVG(avg_aqi)::numeric, 2),
        'ev_count', NULL,
        'sort_order', 2
    ) AS row_data
    FROM other_states

    UNION ALL

    -- Rows 3+: Top 5 State Detail (individual states)
    SELECT jsonb_build_object(
        'category', 'Top 5 State Detail',
        'state', state,
        'avg_aqi', ROUND(avg_aqi::numeric, 2),
        'ev_count', ev_count,
        'sort_order', 3
    ) AS row_data
    FROM top5
    ORDER BY state
) AS sub;
    """
    
    with get_cursor() as cursor:
        cursor.execute(query)
        return cursor.fetchall()


def get_state_pop_den_data():
    query = """
     SELECT
    a.state,
    a.area,
    p.value / s.area_sq_km AS population_density,
    s.area_sq_km,
    ROUND(AVG(a.aqi_value), 2) AS avg_aqi
FROM
    aqi a
JOIN
    population_projection p ON a.state = p.state
JOIN
    state_area s ON a.state = s.state
    GROUP BY
    a.state,
    a.area,
    p.value,
    s.area_sq_km
    """

    with get_cursor() as cursor:
        cursor.execute(query)
        return cursor.fetchall()


