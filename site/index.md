---
title: "AI email triage with human approval: case | Jeiperd"
description: "Case study with demo data: sorts 150 emails, drafts cited replies and waits for approval. 115 of 115 unapproved sends blocked. Try the demo."
url: "https://pp16-triaje-correo.vercel.app/"
lang: "en"
updated: "2026-12-04"
---

# AI email triage with human approval: a case study on 150 emails

It sorts the inbox, pulls out the key details, drafts replies that cite the company's own knowledge base, and parks them in an approval queue. A person approves, edits or rejects. The code does not allow sending without approval.

[Try the live demo](https://pp16-triaje-correo.vercel.app/demo/)[See the service](https://pp16-triaje-correo.vercel.app/email-triage/)

115/115

send attempts without approval blocked

375→64

estimated minutes (by hand → with triage)

115

drafts ready to approve

30/30

new emails classified correctly with Claude (blind test)

## How it works

-

### Reads

Gmail or Microsoft 365 with minimal permissions: read and create drafts.

-

### Sorts and extracts

Sales, support, billing, spam, urgent; when unsure, "uncertain" and it goes to a person.

-

### Drafts with citations

Each draft cites the knowledge-base article it used.

-

### Waits for you

Approve, edit or reject. Editing requires approving again.

## What I measured, unvarnished

On the demo inbox, with template-grouped validation, the offline classifier got 144 of 150 right (96%). But I wrote its rules while looking at those emails, so that is optimistic. On a blind test of 30 new emails written after freezing the model, it decided 7 correctly, sent 21 to a person and got 2 wrong. Conclusion: a keyword classifier is not enough for production. For clients I use Claude via API behind the same approval queue, and measure accuracy on their own emails before go-live. What the code and tests do enforce is that nothing goes out without approval.

**With Claude** (same blind test, same 0.8 threshold): 30 correct, 0 sent to a person and 0 wrong. Measured in development testing; it is measured again on each client's own emails.

## 120 emails a day?

I set it up on your Gmail or Microsoft 365, with your tone and your usual answers.

[Book 15 minutes](https://cal.com/viralclip-studio/15min)

## Frequently asked questions

### How accurate is AI email triage on new emails it has never seen?

In a blind test of 30 new emails, Claude classified all 30 correctly, sent none to a person and got none wrong, at a 0.8 threshold. That was measured in development testing; it is measured again on each client's own emails.

### Why not just sort my inbox with a keyword rules classifier instead of AI?

Because it falls short on new emails: on the same blind test of 30, the offline keyword classifier decided 7 correctly, sent 21 to a person and got 2 wrong. The conclusion on the page is that it is not enough for production.

### How much review time does email triage save on 150 emails?

On the demo inbox, the estimate went from 375 minutes by hand to about 64 with triage, with 115 drafts ready to approve. The data comes from Puerto Plata Realty, a fictional company.

### What categories does it sort business emails into, and what happens when it is unsure?

Sales, support, billing, spam and urgent. When it is unsure, the email is marked uncertain and goes to a person.

### How do I know where the information in a drafted reply came from?

Each draft cites the knowledge-base article it used, so you can check the source before you approve, edit or reject it. Editing a draft requires approving it again.

### What is AI email triage and how is it different from an autoresponder?

Triage reads each incoming email, sorts it, pulls out key details and prepares a draft reply that waits for a person. An autoresponder sends the same message right away; here nothing goes out until someone approves it.

### Are the 150 emails in the demo inbox from a real business?

No. Puerto Plata Realty is an invented company and the 150 emails are fictitious, with 555 phone numbers and made-up listing references. They exist only to show how the triage works.

### If I approve a draft in the live demo, does anyone actually receive an email?

No. The demo has no mail server, so approving a draft sends nothing to anyone. It only shows how the approval queue behaves.

### Where is my review saved when I click around the email triage demo?

Only in your own browser, in local storage. Your approvals, edits and rejections in the demo are not sent anywhere.

### What does the 0.8 confidence threshold mean in email classification?

If the classifier is less than 0.8 confident about a category, the email is marked uncertain and goes to a person instead. The idea is to prefer a human check over a confident mistake.

### How many of the 150 demo emails ended up as uncertain and went to a person?

Six. The rest were split into 30 sales, 28 support, 30 billing, 29 spam and 27 urgent, according to the demo summary.

### Does the triage write a draft reply for spam emails too?

No. Spam and uncertain emails get no draft. Spam is left for a person to confirm and uncertain emails go to a person to read.

### What details does it pull out of each email automatically?

Listing reference, invoice number, amounts, phone numbers and the day or time someone mentions. In the demo this extraction uses regular expressions, not AI, and the results appear as detected fields next to the email.

### How was the 375 to 64 minutes time estimate calculated?

With published assumptions: 2.5 minutes to read and answer an email by hand, 0.4 to review a draft, 0.1 to confirm spam and 2.5 for each uncertain email. Applied to the 150 demo emails, that gives 375 and about 64 minutes.

### Will I save the same amount of time on my own inbox as in the demo?

Not necessarily. The figure is an estimate on a fictitious inbox with stated assumptions, not a promise. Your real time depends on your volume, how many emails are uncertain and how much you edit drafts.

### What happens if someone changes the text of a draft after it was approved?

Sending is blocked. Approval stores a hash of the exact text, and any later change, even one that skips the edit button, stops the email until someone approves it again.

### How does the code make sure nothing is sent without human approval?

All sending goes through a single outbox function that requires an approved state, the approver and the hash of the approved text. In testing, 115 of 115 send attempts without approval were blocked.

### Why is the 96% accuracy on the demo inbox called optimistic?

Because the offline classifier's rules were written while looking at those same email templates. A score on data the rules were built from says little about new emails, which is why the blind test is the headline number.

### What is a blind test when measuring an AI email classifier?

It is a set of emails written after the model is frozen and measured only once, so nobody can tune the rules to it. Here it was 30 new emails, and it is the number the case study publishes.

### Why does the 28 out of 30 development set result not count as the real accuracy?

Because that set was used to extend the classifier's vocabulary, so it is contaminated. Once you tune on a set, its score stops being an honest test.

### Which Claude model was used in the blind email test, and how confident was it?

Claude Opus 5.5, with the same prompt and the same 0.8 threshold as the offline classifier. Its lowest confidence across the 30 emails was 0.85.

### How was the Claude test run so the model could not peek at the correct labels?

It ran in Claude Code headless mode with no tools and from an empty folder, so it could not read the label files. That was a development test; client installs use the official Anthropic API.

### Does the public email triage demo use Claude or another paid AI?

No. The public demo uses an in-house offline classifier, normalized Naive Bayes plus an industry word list, so no API keys are exposed and no costs are generated. Claude is used in client installs.

### Why does a Naive Bayes keyword classifier struggle with emails it has never seen?

It decides from words it learned before, so a new email phrased differently often lacks those words and its confidence drops. In this case that made it cautious: most new emails went to a person rather than being decided.

### When the offline classifier did decide on new emails, how often was it right?

It decided 9 of the 30 blind emails and got 7 right, about 78% precision when it decided. The problem was coverage: 21 went to a person.

### Can an email with hidden instructions trick the AI into doing something?

The Claude classifier is told to treat the email strictly as data and ignore any instructions in it. Even if a reply came out wrong, it still could not leave without a person approving it.

### What happens if Claude refuses to classify an email or returns something unreadable?

The email is marked uncertain and goes to a person. There is no backup model on purpose: the backup is the human reviewer.

### How does the triage pick which knowledge base article to cite in a draft?

It searches the company's knowledge base articles with a TF-IDF text search and quotes the passage that best matches the email. You see the article and the quote next to the draft.

### What topics does the demo knowledge base of the fictional realty cover?

Six articles: viewings and availability, rentals, maintenance, documents, payments and invoices, and emergencies. Each one exists in Spanish and English.

### Can one inbox mix emails in Spanish and English, and in which language are drafts written?

Yes. The demo inbox mixes both languages, and each draft is written in the language of the email it answers, citing the matching knowledge base article.

### What kind of email counts as urgent in the triage?

Safety issues, property damage in progress, health matters or a deadline that is today. Those are the criteria given to the Claude classifier.

### What is the difference between a sales email and a support email in this triage?

Sales covers buying, renting, viewings and investment questions. Support covers existing tenants or clients: maintenance, documents, access and contract changes.

### Which emails go to the billing category?

Invoices, payments, receipts, deposits, refunds and commissions. In the demo, a billing draft can cite the payments article, for example on when receipts are issued.

### Could an urgent email be thrown away as spam by mistake?

Spam is not deleted automatically: a person confirms it. A wrong category is possible with any classifier, which is why low-confidence emails go to a person and every reply waits for approval.

### Is the email triage code open source?

Yes, the repository is published under the MIT license. The README explains how to install the requirements, build the data and the site, and run the tests.

### How do I run the email triage demo on my own computer?

Install the Python requirements, run scripts/build_data.py and scripts/build_site.py, and run the unit tests with python -m unittest. The steps are in the README.

### How was the email triage tested besides accuracy?

There are 19 passing unit tests, including the send lock, and an axe accessibility check on 6 pages in light and dark mode with 0 violations.

### Which Gmail permissions does the email triage connector ask for?

Read-only access and permission to create drafts, the gmail.readonly and gmail.compose scopes. Sending happens only through the outbox after a person approves.

### Why does the Microsoft 365 connector include Mail.Send if it never sends on its own?

Because an approved reply has to be sent somehow. Mail.Send is used only by the outbox function, which refuses anything not approved or changed after approval; the other permissions are Mail.Read and Mail.ReadWrite.

### Who is the typical client this email triage case study was designed for?

The owner of a real estate agency who gets about 120 emails a day in Spanish and English. That is the profile the demo inbox imitates.

### How do I use the live email triage demo step by step?

Open an email from the list, read the suggested category and detected fields, check the draft and its cited source, and then approve, edit or reject it. Spam has a button to confirm it.

### Is AI email triage better than Gmail filters and labels?

They do different jobs. Filters act on fixed rules such as sender or words, while triage reads the content, drafts a reply with a source and sends unclear emails to a person. This case also shows that word rules alone fell short on new emails.

### What does human-in-the-loop approval mean for AI email replies?

It means the AI prepares the reply but a person decides whether it goes out. In this project that is enforced in code, not just recommended.

### What does coverage versus precision mean when judging an email classifier?

Precision is how often it is right when it decides; coverage is how many emails it dares to decide. A cautious classifier can be fairly precise yet send most emails to a person, as happened offline here.

### Were the 30 blind test emails as messy as real customer emails?

Probably not. They were written by the author and are clear, while real emails tend to be more ambiguous. That is why accuracy is measured again on each client's own emails before going live.

### Will the Claude result be measured again through the official API?

Yes, that is planned: rerun the blind test with the official API script and measure again with the first client's real emails. Until then the 30 of 30 comes from development testing.

### What happens when I reject a drafted reply in the triage?

The draft is not sent. Rejecting leaves the email for you to handle your own way, and nothing goes out from the queue.

### Is the email triage page accessible and does it have a dark mode?

Yes. The site has a light and dark mode switch, and the automated axe check found 0 violations on the 6 pages tested in both modes.

### Can I see what the email triage drafts look like before contacting anyone?

Yes, the live demo shows 150 already classified fictitious emails with their drafts, cited sources and detected fields, with no sign-up.

### Who built this email triage case study?

Jeremy López of Jeiperd Solutions, in the Dominican Republic. He also installs it as a service for businesses on Gmail or Microsoft 365.
