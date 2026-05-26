Feature: Sensor Management

  Scenario: Create sensor
    Given user is logged into the application
    And user navigates to sensor page
    When user creates a new sensor
    Then sensor should be created successfully


  Scenario: Search sensor
    Given user is logged into the application
    And user navigates to sensor page
    When user searches the created sensor
    Then created sensor should appear in search result


  Scenario: Edit sensor
    Given user is logged into the application
    And user navigates to sensor page
    When user edits the sensor
    Then sensor should be updated successfully


  Scenario: Delete sensor
    Given user is logged into the application
    And user navigates to sensor page
    When user deletes the updated sensor
    Then sensor should be deleted successfully