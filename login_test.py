import time
import subprocess
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# ============================
# Config
# ============================
APPIUM_SERVER = "http://127.0.0.1:4723"
PACKAGE = "com.gogaming.lt"

# ============================
# Capabilities
# ============================
options = UiAutomator2Options()
options.platform_name = "Android"
options.device_name = "Android Device"

options.app_package = PACKAGE
options.app_activity = ".MainActivity"

options.set_capability("appium:noReset", True)
options.set_capability("appium:forceAppLaunch", True)
options.set_capability("appium:autoGrantPermissions", True)

#剛開始清除緩存
print("🧹 Clearing app cache before starting...")
subprocess.run(["adb", "shell", "pm", "clear", PACKAGE])
print(" Cache cleared!")


print("🚀 Connecting to Appium Server...")
driver = webdriver.Remote(APPIUM_SERVER, options=options)

print("✅ Session created successfully!")


# ============================
# Step0: Ensure App is Open
# ============================
#啟動app
print("Launching app manually...")
driver.activate_app(PACKAGE)
time.sleep(3)

print("Current Foreground App Info:")
print("Package :", driver.current_package)
print("Activity:", driver.current_activity)

if driver.current_package != PACKAGE:
    raise Exception("❌ App did not launch. Still on launcher.")

# ============================
# Step1: 點登入入口
# ============================
login_entry = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "充值")
login_entry.click()
print(" Clicked login entry!")

# Step 2: 找帳號/密碼欄位
# 等待帳號欄位可點擊
username_field = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((AppiumBy.CLASS_NAME, "android.widget.EditText"))
)
username_field.click()
username_field.send_keys("cooper051")

# 等待密碼欄位可點擊
password_field = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((AppiumBy.XPATH, "//android.widget.EditText[@password='true']"))
)
password_field.click()
password_field.send_keys("Aa03080119")
print(" 輸入帳號密碼完成")

# 等待登入按鈕可點擊
login_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "登录"))
)

# 直接點擊
login_button.click()

print(driver.current_activity)
print(driver.contexts)

# 等待首頁出現充值按鈕，確認登入成功
recharge_button = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((AppiumBy.ACCESSIBILITY_ID, "充值"))
)

if recharge_button.is_displayed():
    print("✅ 登入成功！")
else:
    print("❌ 登入失敗！")


# ============================
# Teardown: Close & Clear Cache
# ============================
print("🧹 Closing app and clearing cache...")

driver.terminate_app(PACKAGE)

subprocess.run(["adb", "shell", "pm", "clear", PACKAGE])

print(" Done. App closed + cache cleared.")

driver.quit()
