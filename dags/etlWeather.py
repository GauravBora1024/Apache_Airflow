from airflow import DAg 
from airflow.providers.https.hooks.http import HttpHook          # hook for api 
from airflow.providers.postgres.hooks.postgres import PostgresHook     # hook for postgre to push data
from airflow.decorators import task
from airflow.utils.dates import days_ago


