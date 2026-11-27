# Mossoming Account Deletion

You can delete your Mossoming account and letter data right in the app, or ask for deletion on the web or by email without the app. You don't need to reinstall the app.

## Delete in the app

1. Open Settings in the app.
2. Tap Delete account and follow the steps to confirm.
3. If you signed in with Apple, Moss’s Sign in with Apple access is revoked too. Some older accounts may be asked to confirm with Apple once more to do this.

Deletion happens right away, and the drafts, the focus record, your typewriter's look (colour, model, stickers and effects) and the souvenir list on your phone are erased too. The focus keepsakes stored with your account on the server are deleted too. It can't be undone. If you have a membership subscription, deleting your account does not cancel it, so cancel it in the App Store or Google Play first.

To confirm an in-app deletion after a lost response, we keep a confirmation hash without your account details for 90 days.

## Ask for deletion without the app

- **On the web.** Open our [account deletion request page](https://moss-clubhouse-api-production.motrix.workers.dev/account-deletion?lang=en) and sign in with the Apple or Google account you used for Moss. You can confirm there or ask us to send a link to your registered email first.
- **By email.** Email jmjplearner@gmail.com from the email address registered with your account and ask for deletion.
- **Verification.** If you request an email link, we send it to your registered address, including an Apple private relay address. The link expires after 24 hours. To confirm deletion, sign in with the Apple or Google account you used for Moss.
- We never ask for an ID document, password or letter content.
- You can cancel your request before you confirm it.

## How long it takes

- For a registered account, we send verification instructions within 7 days of your request.
- We aim to delete the account within 7 days of verification.
- The whole process usually finishes within 28 days of your request.
- Private copies of messages you sent through the app are cleaned up separately and deleted within 7 days, and deletion is complete only after that.

## What we delete

- Your account, sign-in sessions and profile (language, time zone, approximate city and terms acceptance records), and the Sign in with Apple relay email status
- Worry letters and replies you wrote, their translations, review results and delivery records
- Replies you wrote to other people (they disappear from the other person's archive too)
- Encouragement letters you wrote or received, their translations, and read and like records
- Letters to your future self and the questions on their paper, summary cards, lookbacks, and the counts of your question, summary card and lookback requests
- Your block list and push tokens for notifications
- Sparks, items, outfits, boxes and reward records, recorded confirmation of age 14 or over
- Focus keepsakes (which keepsakes you gathered and when, and each focus place's total time and days in a row)
- Membership information (product, transaction identifier or purchase token, expiry). Deleting your account does not cancel a subscription in the store.
- Messages you sent through the app and their private copies

## What we keep

We keep some records for a set period for safety and legal compliance, then delete them. See the retention section of our [Privacy Policy](/moss/privacy/) for details.

- **Reports.** Reports you made and reports about your content are kept without user IDs for up to 90 days. The reason and the copy of the content at the time may still identify someone.
- **Restrictions and blocks.** If an operator restricted your account or other people blocked it, we keep a keyed hash of your Apple or Google sign-in identifier with that restriction and the blocking accounts for 1 year after deletion, so they apply again if the same sign-in creates a new account. It holds no account ID, email or letters of yours. The accounts that blocked you are kept by their account IDs, and each block is removed when the person who made it deletes their account.
- **Records of deletion requests made outside the app.** Kept for 90 days after the request is closed, and never more than 180 days after we receive it. We don't store the email address, only a hash.
- **Sparks already given.** Sparks other people earned by replying to your letters, or from your thank-yous and likes, stay with them.
- **Refunded purchase records.** The transaction identifier and time of a refunded or revoked App Store purchase are kept for 3 years, without account information. After three years we remove the original transaction IDs from the refund record. For lifetime purchases, including older purchases of unknown type, we keep only an unlinked fingerprint and refund, notification and any reversal times while older proof of purchase can still be verified.
- **Email.** What we exchanged by email is kept for 90 days after we finish handling your request, and never more than 180 days after we receive it.
- **Database recovery history.** Depending on our server plan, deleted data stays in database recovery history for up to 30 days, then disappears automatically.
- Information the law requires us to keep is kept for that period.

## Revoking Sign in with Apple

When you delete your account in the app, Moss’s Sign in with Apple access is revoked too. If you asked outside the app, or if revocation can't be confirmed, remove Moss yourself under Sign in with Apple in your Apple Account settings. See [Manage Sign in with Apple](https://support.apple.com/en-us/102571). This is separate from deleting your Moss data. If you remove Moss there while you still have a Moss account, the app signs you out on every device but keeps your Moss data. If you delete your Apple Account itself, Apple tells us and we delete your Moss account.

## Contact

If deletion doesn't work or you need help, email jmjplearner@gmail.com.
