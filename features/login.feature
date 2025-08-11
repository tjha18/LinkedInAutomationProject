Feature: Login Feature
  Scenario Outline: Login successfully to the user account
    Given I navigate to https://www.linkedin.com/checkpoint/rm/sign-in-another-account
    When I enter the email as "<email>"
    Then I enter the password as "<password>"
    And I click on the Submit button
    Examples:
      | email                   | password  |
      | jainnritika91@gmail.com | Abcd@2025 |