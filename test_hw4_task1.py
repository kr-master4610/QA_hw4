import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    # 1. Переходим на сайт
    driver.get("http://uitestingplayground.com/textinput")
    yield driver
    driver.quit()


def test_button_text_change(driver):
    wait = WebDriverWait(driver, 10)

    # Текст, который будем вводить
    test_text = "ITCH"

    # 2. Находим поле ввода (input field)
    input_field = wait.until(EC.element_to_be_clickable((By.ID, "newButtonName")))

    # ввод текста
    input_field.send_keys(test_text)
    print(f"Текст '{test_text}' введен в поле.")

    # синяя кнопка

    updating_button = driver.find_element(By.ID, "updatingButton")
    updating_button.click()
    print("Кнопка нажата.")

    # проверо4ка

    wait.until(EC.text_to_be_present_in_element((By.ID, "updatingButton"), test_text))

    new_button_text = updating_button.text

    assert new_button_text == test_text, f"Ожидалось {test_text}, но получили {new_button_text}"
    print(f"Проверка пройдена! Текст кнопки теперь: {new_button_text}")


if __name__ == "__main__":
    pytest.main([__file__])