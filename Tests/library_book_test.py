import pytest
from Lib.common_utils import *
import random
import string
pytest.my_global_variable = []
@pytest.mark.library_api
@pytest.mark.parametrize('bookdetails',bookdetails)
def test_library_add_book_api(library_api_base_url,bookdetails):
    payload = {
        "name": bookdetails[0],
        "isbn": ''.join(random.choices(string.ascii_lowercase,k=3)),
        "aisle": random.randint(111,999),
        "author": bookdetails[1]
    }
    url = f"{library_api_base_url}{ADDBOOK}"
    response = post_api_call(url, payload)
    logger.info(response.json())
    assert_that(response.json()['Msg']).is_equal_to('successfully added')
    pytest.my_global_variable.append((response.json()['ID'],))
    logger.info(pytest.my_global_variable)

@pytest.mark.library_api
def test_library_get_book_api(library_api_base_url):
    url = f"{library_api_base_url}{GETBOOK}"
    params = {
        'ID': pytest.my_global_variable[0]
        #'ID': 'dsad3221'
    }
    response = get_api_call(url,headers='', params=params)
    logger.info(response.json())
    assert_that(pytest.my_global_variable[0]).contains(response.json()[0]['isbn']+str(response.json()[0]['aisle']))

@pytest.mark.library_api
def test_library_get_book_not_present_api(library_api_base_url):
    url = f"{library_api_base_url}{GETBOOK}"
    params = {
        'ID': 'dsa2311123'
    }
    response = get_api_call(url, headers='', params=params)
    logger.info(response.json())
    assert_that(response.json()['msg']).is_equal_to('The book by requested bookid / author name does not exists!')




    # url = f"{library_api_base_url}{DELETEBOOK}"
    # payload = {
    #     'ID': bookid
    # }
    # response = post_api_call(url,payload)
    # logger.info(response.json())
    # assert_that(response.json()['msg']).is_equal_to('book is successfully deleted')



