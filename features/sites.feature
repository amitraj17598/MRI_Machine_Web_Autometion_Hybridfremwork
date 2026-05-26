Feature: Sites Management

  Scenario: Complete sites workflow

    Given user is logged into the application
    And user navigates to sites page

    When user adds a new site
    And user updates the site
    And user deletes the updated site

    Then sites workflow should complete successfully