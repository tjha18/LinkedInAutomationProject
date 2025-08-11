from behave import Given, When, Then
from features.PageObjects.LoginPage import Login
from Utilities.configReader import read_config


@Given(u'I navigate to https://www.linkedin.com/checkpoint/rm/sign-in-another-account')
def step_impl(context):
    context.reg = Login(context.driver)
    context.reg.open_url(read_config("basic info","testsiteurl"))


@When(u'I enter the email as "{email}"')
def step_impl(context, email):
     context.reg.enter_email(email)


@Then(u'I enter the password as "{password}"')
def step_impl(context, password):
     context.reg.enter_password(password)

@Then(u'I click on the Submit button')
def step_impl(context):
     context.reg.sign_in()


