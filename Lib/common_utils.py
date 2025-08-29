import logging
import requests
from assertpy.assertpy import assert_that
from Config.api_config import *
from Test_Data.api_test_data import *

logger = logging.getLogger()


# GET api call
def get_api_call(url, headers={'Content-Type': 'application/json'}, params={}):
    response = requests.get(url, headers=headers, params=params)
    assert_that(response.status_code).is_equal_to(200)
    return response

# POST api call
def post_api_call(url, payload={}, headers={'Content-Type': 'application/json'}, params={}, data=None):
    response = requests.post(url, data, json=payload, headers=headers, params=params,verify=False)
    assert_that(response.status_code).is_equal_to(200)
    return response

# DELETE api call
def delete_api_call(url, payload={}, headers={'Content-Type': 'application/json'}, params={}):
    response = requests.delete(url, json=payload, headers=headers, params=params)
    assert_that(response.status_code).is_equal_to(200)
    return response
