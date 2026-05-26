Feature: Notification Management

  Scenario: Verify Alert Notification Filters and Mark All Read

    Given user is logged into the application
    And user navigates to notification page

    When user applies notification filters
    And user clicks on mark all as read button

    Then all notifications should be marked as read successfully