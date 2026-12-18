# Loan Approval Checker: Mendix build plan

Track B of AI Datathon 2026. Submission closes Thursday 17 December 2026 at 6:00 PM; the demo is Friday 18 December at 10 AM.

The app is one form. The user picks credit history and property area, presses **Check application**, and sees how often similar past applications were approved. It matches slide 10 of the deck.

It is a lookup of past approval rates, **not** the Random Forest running live. Say so if a judge asks.

Menu names below are for Studio Pro 11.12 and may differ slightly on your screen.

## The rules

These rates were recalculated from `loan_approval_cleaned.csv` (614 applications) and match the deck.

| Credit history | Area | Approved / total | App shows | Result |
|---|---|---|---|---|
| Meets guidelines | Semiurban | 175 / 203 | 86% | Likely approved |
| Meets guidelines | Urban | 132 / 171 | 77% | Likely approved |
| Meets guidelines | Rural | 108 / 151 | 72% | Likely approved |
| Doesn't meet | Semiurban | 4 / 30 | 13% | Likely rejected |
| Doesn't meet | Rural | 2 / 28 | 7% | Likely rejected |
| Doesn't meet | Urban | 1 / 31 | 3% | Likely rejected |

Likely approved means 50% or more.

## 1. Create the app

1. Open Studio Pro and sign in with your own Mendix account.
2. Create a new app from the **Blank Web App** template. Name it `LoanApprovalChecker`.
3. Do everything below in the module `MyFirstModule`. If you rename the module, change the name in the expressions too.

## 2. Domain model

Add two enumerations (right-click the module > Add other > Enumeration):

| Enumeration | Value name | Caption |
|---|---|---|
| `CreditHistory` | `Meets` | Meets guidelines |
| | `DoesNotMeet` | Doesn't meet guidelines |
| `PropertyArea` | `Semiurban` | Semiurban |
| | `Urban` | Urban |
| | `Rural` | Rural |

Add one entity, `LoanCheck`, with **Persistable = No** (nothing is stored in the database):

| Attribute | Type | Default |
|---|---|---|
| `CreditHistory` | Enumeration `CreditHistory` | none |
| `PropertyArea` | Enumeration `PropertyArea` | none |
| `ApprovalPercent` | Integer | 0 |
| `Result` | String (50) | empty |
| `Explanation` | String (200) | empty |

## 3. Microflow `ACT_CheckLoan`

Parameter: `LoanCheck` (object, type `LoanCheck`).

**Step 1: check that both fields are filled in.** Without this, a blank form would be shown as "Likely rejected".

Add a decision with this expression:

```
$LoanCheck/CreditHistory != empty and $LoanCheck/PropertyArea != empty
```

On **false**: add a *Change object* that sets `Result` to `''`, with *Refresh in client* = Yes. Then add a *Show message* (type Warning) with the text `Choose a credit history and a property area.`, and end.

On **true**: continue to step 2.

**Step 2: look up the rate.** Add a *Change object* on `LoanCheck` that sets `ApprovalPercent` to:

```
if $LoanCheck/CreditHistory = MyFirstModule.CreditHistory.Meets then
  (if $LoanCheck/PropertyArea = MyFirstModule.PropertyArea.Semiurban then 86
   else if $LoanCheck/PropertyArea = MyFirstModule.PropertyArea.Urban then 77
   else 72)
else
  (if $LoanCheck/PropertyArea = MyFirstModule.PropertyArea.Semiurban then 13
   else if $LoanCheck/PropertyArea = MyFirstModule.PropertyArea.Urban then 3
   else 7)
```

**Step 3: set the text.** Add a second, separate *Change object* after it, with *Refresh in client* = Yes. It must be separate because it uses the new percentage.

`Result`:

```
if $LoanCheck/ApprovalPercent >= 50 then 'Likely approved' else 'Likely rejected'
```

`Explanation`:

```
'Similar past applications were approved ' + toString($LoanCheck/ApprovalPercent) + '% of the time.'
```

## 4. Page `LoanChecker`

1. Add a blank page named `LoanChecker` with a page parameter `LoanCheck` of type `LoanCheck`.
2. Add a heading: **Loan Approval Checker**.
3. Add a Data view with the page parameter as its source. Make sure it is editable.
4. Inside it, add an input for each of the two choices, with the labels **Credit history** and **Property area**. A combo box or radio buttons both work.
5. Add a button, **Check application**, that calls the microflow `ACT_CheckLoan`.
6. Below the button, add a container that is visible only when:
   ```
   $currentObject/Result != ''
   ```
   Put these in it:
   - Large text: `{1} · {2}%` with the parameters `Result` and `ApprovalPercent`
   - Normal text: `{1}` with the parameter `Explanation`
7. At the bottom, add small text: *Based on 614 past applications. A class project, not a real lending decision.*

## 5. Open the form at start-up

1. Add a microflow `ACT_OpenChecker`: *Create object* `LoanCheck`, then *Show page* `LoanChecker` with that object.
2. In **Navigation**, set the default home page to `ACT_OpenChecker`.

## 6. Test

Press Run Locally, then try every row:

| Credit history | Area | Expected |
|---|---|---|
| Meets | Semiurban | Likely approved · 86% |
| Meets | Urban | Likely approved · 77% |
| Meets | Rural | Likely approved · 72% |
| Doesn't meet | Semiurban | Likely rejected · 13% |
| Doesn't meet | Urban | Likely rejected · 3% |
| Doesn't meet | Rural | Likely rejected · 7% |
| (blank) | any | Warning message, no result |

## 7. Publish so the judges can open it

1. To let people open it without signing in, go to **App > Security**, set the level to **Production**, and allow anonymous users with the `User` role.
2. Give the module's `User` role access to the page `LoanChecker` and to both microflows.
3. Give the same role an access rule on `LoanCheck`: may create objects, read and write on all attributes.
4. Clear everything in the Errors pane.
5. Press **Publish**, wait for it to finish, and copy the app link.
6. Open the link in a private browser window and repeat two of the tests.

Free Mendix apps go to sleep when nobody uses them. Open the link a few minutes before the demo.

If publishing fails near the deadline, take a screenshot of the app running locally and demo it from your laptop.

## 8. Finish the submission

- [ ] Put the app link on slide 10, in place of `[paste Mendix app URL]`
- [ ] Add a screenshot of a "Likely approved · 86%" result
- [ ] Fill in the team name and member names on slide 1
- [ ] Put the app link in the form's Track B field

## Questions judges may ask

**Does the app run your model?** No. It uses the two inputs linked most strongly to approval and shows the approval rate of similar past applications.

**Why only two inputs?** Credit history separates the groups most (79% against 8%), followed by property area. Income made almost no difference.

**How reliable is it?** The "meets guidelines" groups have 151 to 203 applications each. The "doesn't meet" groups have only about 30 each, so 3%, 7% and 13% are rough figures.

**What about missing credit history?** 50 applications had none, and the cleaning counted them as "meets guidelines". They were approved 74% of the time, so this lowers those rates slightly.
