import pytest


def pytest_addoption(parser):
    parser.addoption(
        '--library-api-base-url', action='store', default='https://216.10.245.166',
        help='Base URL for the Library API tests'
    )
    parser.addoption(
        '--build-version', action='store', default='',
        help='Build version under test'
    )


# Register custom command line argument through conftest.py
@pytest.fixture
def library_api_base_url(request):
    return request.config.getoption('--library-api-base-url')


@pytest.fixture
def build_version(request):
    return request.config.getoption('--build-version')


# Override report title
def pytest_html_report_title(report):
    ''' modifying the title  of html report'''
    report.title = "Library API Automation Report"


# Remove not required fields from html report
def pytest_configure(config):
    removable_feilds = ['Packages', 'Plugins', 'JOB_NAME', 'EXECUTOR_NUMBER', 'BUILD_TAG', 'BUILD_URL', 'BUILD_ID',
                        'CI', 'Python', 'JENKINS_URL', 'NODE_NAME', 'WORKSPACE', 'GIT_URL', 'Platform']
    config._metadata['BUILD_VERSION'] = config.getoption("--build-version")
    for field in removable_feilds:
        try:
            config._metadata.pop(field)
        except:
            KeyError



