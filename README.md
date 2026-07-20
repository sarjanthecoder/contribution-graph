# Projects Collection

A repository of utility scripts, algorithms, and data structures.

## Modules

- `utils/` - Math, string, and file helpers
- `algorithms/` - Sorting & searching
- `data_structures/` - Stack, Queue, LinkedList, BST
- `scripts/` - Standalone tools
- `tests/` - Unit tests


from selenium import webdriver
from selenium.webdriver.common.by import By

# Launch browser
driver = webdriver.Chrome()
driver.get("url")

# Login
driver.find_element(By.ID, "username").send_keys("admin")
driver.find_element(By.ID, "password").send_keys("1234")
driver.find_element(By.ID, "login").click()

# Add Product
driver.find_element(By.ID, "addProduct").click()
driver.find_element(By.ID, "productName").send_keys("Item1")
driver.find_element(By.ID, "quantity").send_keys("5")
driver.find_element(By.ID, "save").click()

print("Test Completed")

# Close browser
driver.quit()
