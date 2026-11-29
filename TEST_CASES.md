# GMAIL APPLICATION – TEST CASES
## AI Agent-Based Testing of Gmail Application

### 1. Test Case Overview

**Project Name:** AI Agent-Based Testing of Gmail Application

**Application Under Test:** Gmail

**Testing Framework:** Python, Pytest, Gmail API

**Test Case Types:**
- Positive Testing
- Negative Testing
- Boundary Testing
- Edge Case Testing

### 2. Test Case Execution Status

The following test cases describe the planned validation scenarios. Actual results must be recorded only after the corresponding test has been executed.

| Status | Meaning |
|---|---|
| Not Executed | Test has not been executed |
| Pass | Actual result matches expected result |
| Fail | Actual result differs from expected result |
| Blocked | Test cannot be executed due to a limitation |

---

### 3. Positive Test Cases

| Test Case ID | Test Scenario | Test Steps | Expected Result |
|---|---|---|---|
| TC_POS_001 | Send an email | Compose an email with valid recipient, subject and body. Click Send. | Email should be sent successfully. |
| TC_POS_002 | Receive an email | Send an email to the test account and retrieve Inbox messages. | Received email should appear in Inbox. |
| TC_POS_003 | Send email with CC | Enter valid To and CC recipients and send the email. | Email should contain the correct To and CC headers. |
| TC_POS_004 | Send email with BCC | Enter valid To and BCC recipients and send the email. | Email should contain the correct BCC information without exposing BCC recipients in the normal recipient view. |
| TC_POS_005 | Reply to email | Open an existing email and send a reply. | Reply should be sent in the original conversation thread. |
| TC_POS_006 | Reply All | Select Reply All for an email with multiple recipients. | Reply should include the intended original recipients. |
| TC_POS_007 | Forward email | Forward an existing email to a valid recipient. | Forwarded email should be sent successfully with the original content. |
| TC_POS_008 | Search email | Search using an existing keyword. | Matching emails should be returned. |
| TC_POS_009 | Archive email | Archive an email from Inbox. | Email should no longer have the INBOX label. |
| TC_POS_010 | Restore archived email | Add the INBOX label to an archived email. | Email should appear in Inbox again. |
| TC_POS_011 | Create label | Create a custom Gmail label. | Label should be created successfully. |
| TC_POS_012 | Apply label | Apply an existing label to an email. | Email should contain the selected label. |
| TC_POS_013 | Mark as read | Mark an unread email as read. | Email should have read status. |
| TC_POS_014 | Star email | Add a star to an email. | Email should have the STARRED label. |
| TC_POS_015 | Send attachment | Compose an email with a valid attachment. | Email should contain the attachment. |

### 4. Negative Test Cases

| Test Case ID | Test Scenario | Test Steps | Expected Result |
|---|---|---|---|
| TC_NEG_001 | Invalid recipient | Enter an invalid email address while composing. | Gmail should reject or validate the invalid address appropriately. |
| TC_NEG_002 | Missing recipient | Attempt to send an email without a recipient. | Gmail should prevent sending and request a recipient. |
| TC_NEG_003 | Empty email body | Send an email with a valid recipient but no message body. | Gmail should handle an empty body according to its supported behavior. |
| TC_NEG_004 | Invalid login credentials | Attempt login using incorrect credentials. | Login should fail and an appropriate error should be displayed. |
| TC_NEG_005 | Invalid search keyword | Search using a keyword that does not match any email. | No matching emails should be returned. |
| TC_NEG_006 | Remove non-existing label | Attempt to remove a label that is not associated with an email. | Operation should be handled without an unexpected error. |
| TC_NEG_007 | Retrieve invalid message ID | Request a message using an invalid message ID. | Gmail API should return an appropriate error response. |
| TC_NEG_008 | Access unavailable attachment | Request an invalid attachment ID. | Attachment retrieval should fail safely. |

### 5. Boundary Test Cases

| Test Case ID | Test Scenario | Test Steps | Expected Result |
|---|---|---|---|
| TC_BND_001 | Minimum recipient count | Send an email to one valid recipient. | Email should be sent successfully. |
| TC_BND_002 | Multiple recipients | Send an email to multiple valid recipients. | All intended recipients should be included. |
| TC_BND_003 | Empty subject | Send an email without entering a subject. | Gmail should handle the empty subject according to its supported behavior. |
| TC_BND_004 | Long subject | Enter a long subject and send the email. | Gmail should handle the subject according to supported limits. |
| TC_BND_005 | Large email body | Compose an email with a large amount of text. | Gmail should handle the message within supported limits. |
| TC_BND_006 | Attachment size limit | Attempt to attach a file at and beyond the supported attachment size limit. | Gmail should accept or reject the attachment according to its documented limits. |

### 6. Edge Test Cases

| Test Case ID | Test Scenario | Test Steps | Expected Result |
|---|---|---|---|
| TC_EDGE_001 | Special characters in subject | Enter special characters in the subject and send an email. | Subject should be handled and displayed correctly. |
| TC_EDGE_002 | Unicode email content | Send an email containing emojis and non-English characters. | Message content should be preserved correctly. |
| TC_EDGE_003 | Duplicate recipients | Enter the same email address in multiple recipient fields. | Gmail should handle duplicate recipients appropriately. |
| TC_EDGE_004 | Rapid repeated actions | Perform repeated archive or star actions on the same email. | Final email state should remain consistent. |
| TC_EDGE_005 | Empty search query | Submit an empty search query. | Gmail should handle the empty query without unexpected failure. |
| TC_EDGE_006 | Attachment with special filename | Send an attachment with spaces and special characters in its filename. | Attachment filename should be preserved correctly. |
| TC_EDGE_007 | Reply to an old email | Reply to an existing older conversation. | Reply should be associated with the correct conversation. |
| TC_EDGE_008 | Restore deleted email | Restore an email from Trash. | Email should be restored to the appropriate location. |

---

### 7. End-to-End Test Scenarios

**E2E_001 – Compose, CC/BCC and Send**
1. Compose a new email.
2. Enter To, CC and BCC recipients.
3. Enter subject and message body.
4. Send the email.
5. Verify the sent message and recipient headers.

**Expected Result:** Email should be sent with the intended recipient information.

**E2E_002 – Receive, Reply and Forward**
1. Receive an email in the test account.
2. Open the email.
3. Reply to the email.
4. Forward the email to another controlled test recipient.
5. Verify the conversation thread.

**Expected Result:** Reply and forward operations should be completed successfully.

**E2E_003 – Search Email**
1. Search using sender information.
2. Search using subject.
3. Search using a message keyword.
4. Verify the returned messages.

**Expected Result:** Search results should match the selected criteria.

**E2E_004 – Label and Archive**
1. Create a custom label.
2. Apply the label to an email.
3. Archive the email.
4. Search for the email using the custom label.

**Expected Result:** Archived email should remain accessible through its custom label.

**E2E_005 – Attachment Validation**
1. Compose an email with a valid attachment.
2. Send it to the controlled test account.
3. Retrieve the received email.
4. Download the attachment.
5. Compare the downloaded content with the original file.

**Expected Result:** Downloaded attachment content should match the original file.

---

### 8. Test Execution Record

| Field | Details |
|---|---|
| Project | AI Agent-Based Testing of Gmail Application |
| Test Environment | Windows 11 |
| Automation Tool | Python and Pytest |
| API | Gmail API |
| Total Designed Test Cases | 37 |
| Actual Passed | To be updated after execution |
| Actual Failed | To be updated after execution |
| Blocked | To be updated after execution |
| Not Executed | To be updated after execution |

### 9. Important Testing Notes

- These are designed test cases, not proof that all scenarios have been executed.
- Existing API automation scripts cover several Gmail functionalities.
- Some scenarios have partial automation coverage.
- Live Gmail UI login automation is limited by Google's security protections.
- Boundary and edge cases listed above require separate execution before they can be marked as passed.
- Do not report hypothetical defects as confirmed application defects.

### 10. Conclusion

These test cases provide a structured approach for validating Gmail functionality through positive, negative, boundary, and edge testing.

They can be used as a reference for manual testing, API automation, regression testing, and AI-assisted QA activities.
### Test Case: Received Email Attachment Download Verification

| Field | Details |
|---|---|
| Test Case ID | TC_ATTACHMENT_02 |
| Test Scenario | Verify attachment download from received email |
| Test Objective | Verify that an attachment in an Inbox email can be retrieved and its content validated |
| Preconditions | Gmail API authorization is available |
| Test Steps | 1. Send an email with a text attachment to the dedicated test account. 2. Search for the email in Inbox. 3. Verify the Inbox label. 4. Retrieve the attachment. 5. Validate the downloaded file content. |
| Expected Result | Email is available in Inbox, attachment is retrieved, and downloaded content matches the original content. |
| Actual Result | Email was found in Inbox. Attachment was downloaded and content matched successfully. |
| Status | PASS |
| Test Type | Gmail API Automation |

### Test Case: Gmail Language Settings Retrieval

| Field | Details |
|---|---|
| Test Case ID | TC_SETTINGS_01 |
| Test Scenario | Retrieve Gmail display language settings |
| Test Objective | Verify that Gmail language settings can be retrieved using the Gmail API |
| Preconditions | Gmail API authorization is available |
| Test Steps | 1. Connect to Gmail API. 2. Retrieve language settings. 3. Verify the response. |
| Expected Result | Gmail language settings are retrieved successfully. |
| Actual Result | Display language returned as `en`. |
| Status | PASS |
| Test Type | Gmail API Automation |
