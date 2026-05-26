# features/customer.feature

Feature: Customer Management
  As a user
  Main customer create, update aur delete karna chahta hoon

  Scenario: TC_01 Customer create update aur delete karo
    Given user customer page pe hai
    When user naya customer banaye
    And user customer ko update kare
    And user customer ko delete kare
    Then customer workflow complete ho gaya
