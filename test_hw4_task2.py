import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://bonigarcia.dev/selenium-webdriver-java/loading-images.html")
    yield driver
    driver.quit()


def test_loading_images_alt_text(driver):
    wait = WebDriverWait(driver, 15)

    print("Ждем появления изображения с наградой...")

    # 1. Мы ищем изображение, у которого атрибут alt СРАЗУ равен 'award'
    award_image = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "img[alt='award']"))
    )

    alt_value = award_image.get_attribute("alt")
    print(f"Найдено изображение с атрибутом: '{alt_value}'")

    #  Проверяем
    assert alt_value == "award", f"Ошибка! Ожидали award, но нашли {alt_value}"

    # ДОполнительно проверим, что это именно картинка (тег img)
    assert award_image.tag_name == "img"

    print("Тест пройден успешно!")


if __name__ == "__main__":
    pytest.main([__file__])