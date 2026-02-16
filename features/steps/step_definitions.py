"""
Step definicion for the number round feature
"""

from behave import given, when, then
from src.number_rounding import round_number

@given('the number is {number}')
def step_given_a_number(context, number):
    context.number = float(number)

@given('the decimal number count is {decimalcount}')
def step_given_a_decimal(context, decimalcount):
    context.decimalcount = int(decimalcount)

@when('round the number')
def step_when_round_the_number(context):
    context.result = round_number(context.number, context.decimalcount)

@then('the result should be "{expected_result:g}"')
def step_then_the_result_should_be(context, expected_result):
    assert context.result == float(expected_result)