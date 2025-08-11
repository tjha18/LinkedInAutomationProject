import allure
from selenium import webdriver
from Utilities.configReader import read_config


#Hooks
def before_scenario(context, scenario):
    browser = read_config("basic info","browser")
    if browser == "chrome":
        chrome_operations = webdriver.ChromeOptions()
        chrome_operations.add_experimental_option(name="detach", value=True)
        context.driver = webdriver.Chrome(chrome_operations)
    elif browser == "edge" :
        edge_operations = webdriver.EdgeOptions()
        edge_operations.add_experimental_option(name="detach", value=True)
        context.driver = webdriver.Edge(edge_operations)

    else:
        raise ValueError(f"Unsupported browser: {read_config("basic info","browser")}")


def after_scenario(context, scenario):
    context.driver.quit()
    #pass

def after_step(context, step):
    print()
    if step.status == 'failed' :
        allure.attach(context.driver.get_screenshot_as_png(), name='screenshot',
                      attachment_type=allure.attachment_type.PNG)

