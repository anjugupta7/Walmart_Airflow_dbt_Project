from airflow.sdk import dag, task

@dag
def orchestrate():

    @task
    def ingest_cdc():
        print("cdc data ingested...")

    @task
    def transform():
        print("Transforming data...")

    @task.bash
    def clean_target():
        return "rm -rf /opt/airflow/walmart_project/target && rm -rf /opt/airflow/walmart_project/logs"

    @task.bash
    def source_freshness():
        # Manually set the working directory using the 'cd' command before running the dbt command
        return "cd /opt/airflow/walmart_project && dbt source freshness"

    @task.bash
    def silver_technical():
        return "cd /opt/airflow/walmart_project && dbt run --models silver_t.*"

    ingest_cdc() >> clean_target() >> source_freshness() >> silver_technical()

orchestrate_dag = orchestrate()
