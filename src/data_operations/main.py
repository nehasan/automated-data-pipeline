from data_operations.insert import insert_current_data
from api_requests.weather.mock import mock_fetch_current_data


def fetch_n_load():
    insert_current_data(
        mock_fetch_current_data()
    )


if __name__ == '__main__':
    fetch_n_load()
