# features/analytics.feature

Feature: Analytics Verification
  As a user
  Main analytics page pe devices aur time ranges verify karna chahta hoon

  Background:
    Given user analytics page pe hai

  Scenario: TC_01 Compare Across Devices aur Time Buttons verify karo
    When user across devices module chalaye site "MRI Diagnosis center" device "Demo Device" staff "ramesh" staff device "Dev_1236"
    Then across devices module verified ho gaya

  Scenario: TC_02 Parallel Time Ranges verify karo
    When user parallel time ranges verify kare site "MRI Diagnosis center" device "Demo Device"
    Then parallel time range verified ho gaya
