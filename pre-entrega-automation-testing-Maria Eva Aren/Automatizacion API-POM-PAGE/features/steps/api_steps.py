from behaven import given, when, then
import requests

BASE_URL = "http://jsonplaceholder.typicode.com/"


@given('la API está disponible')
def step_available(context):
    context.base_url = BASE_URL

@when('hago GET a "{endpoint}"')
def step_get(context, endpoint)
    context.response = requests.get(f"{context.base_url}{endpoint}")

@when ('hago POST a "{endpoint}" con:')
def step_post_with_table(content, endpoint):
    data = {}


    for row in context.table:
        data[row[0]] = row[1]

    context.response = requests.post(f"{context.base_url}{endpoint}", json=data)    

@then('el status debe ser {status_code:d}')
def step_check_status(context, status_code):
    assert context.response.status_code == status_code



