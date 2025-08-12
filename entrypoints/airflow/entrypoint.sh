#!/bin/bash

export PYTHONPATH=$PYTHONPATH:/opt/airflow/src
airflow db migrate
airflow standalone