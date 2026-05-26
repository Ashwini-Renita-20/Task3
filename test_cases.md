# Test Cases Performed

| Test Case ID | Test Scenario | Test Data | Expected Result | Status |
|---|---|---|---|---|
| TC_01 | Valid Login Test | Username: standard_user Password: secret_sauce | User should login successfully and inventory page should open | PASS |
| TC_02 | Invalid Login Test | Username: wrong_user Password: wrong_pass | Error message should appear for invalid credentials | PASS |
| TC_03 | Empty Fields Test | No username and password entered | Validation message should appear | PASS |
| TC_04 | Locked Out User Test | Username: locked_out_user Password: secret_sauce | Locked out user error message should appear | PASS |

---

# Expected Error Messages

| Test Case | Expected Error Message |
|---|---|
| Invalid Login | Epic sadface: Username and password do not match any user |
| Empty Fields | Username is required |
| Locked Out User | Sorry, this user has been locked out. |

---

# Result

All test cases executed successfully using Selenium automation testing.