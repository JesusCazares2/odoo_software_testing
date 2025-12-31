**** Settings ***
Library    SeleniumLibrary

*** Variables ***
${SERVER}          http://localhost:8069
${USERNAME}        admin
${PASSWORD}        admin
${BROWSER}         Chrome
${CHROMEDRIVER}    /usr/bin/chromedriver
${CHROME_BINARY}   /snap/bin/chromium
${PRODUCT_NAME}    Pizza

*** Keywords ***
Open Browser To Login
    ${options}=    Evaluate    sys.modules['selenium.webdriver'].ChromeOptions()    sys, selenium.webdriver
    Call Method    ${options}    add_argument    --no-sandbox
    Call Method    ${options}    add_argument    --disable-dev-shm-usage

    Open Browser    ${SERVER}/web/login
    ...    browser=Chrome
    ...    options=${options}
    ...    executable_path=${CHROMEDRIVER}
    Maximize Browser Window

    # Login
    Wait Until Page Contains Element    name=login    30s
    Input Text      name=login       ${USERNAME}
    Input Password  name=password    ${PASSWORD}
    Click Button    xpath=//button[@type='submit']
    Wait Until Page Contains Element    xpath=//div[contains(@class,'o_action_manager')]    30s

Open Lunch Module
    Go To    ${SERVER}/web#menu_id=154&action=354&model=lunch.product&view_type=kanban
    Wait Until Page Contains Element    xpath=//div[contains(@class,'o_kanban_record')]    20s

Add Product To Cart
    [Arguments]    ${product_name}
    Wait Until Page Contains Element    xpath=//div[contains(@class,'o_kanban_record') and .//span[text()='${product_name}']]    60s
    Click Element    xpath=//div[contains(@class,'o_kanban_record')]//span[text()='${product_name}']
    Wait Until Page Contains Element    xpath=//div[contains(@class,'modal-content')]//textarea[contains(@class,'o_field_text')]    15s
    Input Text    xpath=//div[contains(@class,'modal-content')]//textarea[contains(@class,'o_field_text')]    ""
    Press Keys    xpath=//div[contains(@class,'modal-content')]//textarea[contains(@class,'o_field_text')]    \\09
    Wait Until Element Is Visible    xpath=//div[contains(@class,'modal-content')]//button[normalize-space()='Add To Cart']    20s
    Click Element    xpath=//div[contains(@class,'modal-content')]//button[normalize-space()='Add To Cart']
    Sleep    2s

Check Product In Cart
    [Arguments]    ${product_name}
    # Wait until the product appears inside the cart list
    Wait Until Page Contains Element    xpath=//ul[contains(@class,'o_lunch_widget_lines')]//li//*[contains(text(),'${product_name}')]  20s

Close Browser After Test
    Close Browser

*** Test Cases ***
TC01 Login And Open Lunch
    Open Browser To Login
    Open Lunch Module
    Close Browser After Test

TC02 Positive: Check Lunch Product is in Cart
    Open Browser To Login
    Open Lunch Module
    Add Product To Cart    ${PRODUCT_NAME}
    Check Product In Cart   ${PRODUCT_NAME}
    Close Browser After Test

TC03 Negative: Confirm Order Without Having Enough Money
    Open Browser To Login
    Open Lunch Module
    Add Product To Cart    ${PRODUCT_NAME}
    Wait Until Page Contains Element    xpath=//button[contains(@class,'o_lunch_widget_order_button')]    15s
    Click Button    xpath=//button[contains(@class,'o_lunch_widget_order_button')]
    Wait Until Page Contains Element    xpath=//div[contains(@class,'modal-content')]//h4[contains(text(),'Validation Error')]    15s    
    Close Browser After Test
