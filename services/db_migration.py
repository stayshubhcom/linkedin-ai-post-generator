from services.db_service import DBService


class DBMigration:

    def run(self):

        conn = DBService().get_connection()
        cursor = conn.cursor()

        cursor.execute("""
        drop table if exists trends;
        CREATE TABLE IF NOT EXISTS trends (
            id SERIAL PRIMARY KEY, 
            source TEXT,  -- where trend came from
            title TEXT,   -- topic
            url TEXT,     -- reference
            raw_signal FLOAT DEFAULT 0, -- raw source strength
            signal_score FLOAT DEFAULT 0, -- normalized trend score
            controversy_score FLOAT DEFAULT 0,  -- debate potential
            filtered BOOLEAN DEFAULT FALSE,   -- vocabulary filtering result
            collected_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP -- timestamp
        );
        ALTER TABLE trends
        ADD CONSTRAINT unique_trend UNIQUE (title);
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS posts (
            id SERIAL PRIMARY KEY,
            topic TEXT,
            content TEXT,
            post_type TEXT,
            image_path TEXT,
            linkedin_post_id TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS analytics (
            id SERIAL PRIMARY KEY,
            post_id INTEGER,
            views INTEGER,
            likes INTEGER,
            comments INTEGER,
            shares INTEGER,
            collected_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS learning_metrics (
            id SERIAL PRIMARY KEY,
            post_type TEXT,
            avg_engagement FLOAT,
            sample_size INTEGER,
            last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS topic_history (
            id SERIAL PRIMARY KEY,
            topic TEXT,
            engagement_score FLOAT,
            posted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """)

        conn.commit()
        cursor.close()

        print("Database migration completed.")