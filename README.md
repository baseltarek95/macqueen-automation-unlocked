MacQueen Appium Automation Documentation
This README provides step-by-step instructions and explanations for setting up, running, and contributing to the MacQueen Appium Automation framework.
________________________________________
1. Prerequisites
Before you begin, ensure you have the following installed and configured:
1.	Python 3.8+ (added to your PATH)
2.	Git (for cloning and pushing code)
3.	Node.js & npm (for Appium server)
4.	Appium CLI: npm install -g appium
5.	Android SDK (or Xcode for iOS):
  •	Set ANDROID_HOME environment variable
  •	Ensure adb is on your PATH
6.	A real or virtual device (emulator) connected and ready
________________________________________
2. Project Structure
      DIRECTORY	DESCRIPTION
          ConfigrationData/	INI files with locators & config settings

          Excel/	Excel test-data (e.g. cities list)

          Page/	Page Object Model classes

          TestCases/	pytest tests & fixtures

          Utilities/	Helpers: config reader, data provider, scroll

          Logs/	Auto-generated run logs

          allureReports/	Allure result files (git-ignored)

          requirements.txt	Python dependencies
________________________________________

3. Configuration:
   
      (under ConfigrationData/):
   
          •	Contains locator keys in [locators]
          •	Other settings (URLs, timeouts) in separate sections
   
      (under Excel/):
   
          •	Data-driven inputs (e.g. list of search cities)
   
      (under TestCases/):
   
          •	Defines desired capabilities for Appium
________________________________________
4. Installation
    Clone the repo:
        git clone git@github.com:MacQueenTech/macqueen-automation.git
   
        cd macqueen-automation
   
        Create & activate virtual env:
           python -m venv .venv

        Install Python packages:
            pip install -r requirements.txt
________________________________________
5. Running Tests
   
    Start Appium (default port 4723):
   
 	        appium
   
    Execute tests:
   
        •	Run all tests:
   
 	             pytest TestCases --alluredir=allureReports
   
        •	Run specific test:
   
 	             pytest TestCases/test_search_hotel.py --alluredir=allureReports
 	
 	 6. Generating Reports
        After tests complete:
      
            allure serve allureReports
      
This will launch a browser-based Allure report with detailed test results.
________________________________________
