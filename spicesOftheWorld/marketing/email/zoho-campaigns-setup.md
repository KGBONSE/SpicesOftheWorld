# Zoho Campaigns: end-to-end setup for Fudi People

Written 2026-11-28. Zoho's menus move around; if a name below doesn't match exactly,
search for it in the Zoho help centre.

## Where things stand (from your Zoho emails)

| Done | What |
|---|---|
| Yes | Zoho account (EU/UK data centre), Zoho Workplace Mail 10GB paid yearly (renews 2027-10-12) |
| Yes | `info@fudipeople.com` mailbox. Zoho support confirmed on 10 Nov that MX, SPF and DKIM are verified for fudipeople.com |
| Trial | Zoho CRM (trial emails since mid-October) |
| No | Zoho Campaigns is a **separate app** from Mail and CRM. There's no sign of it being set up yet |

## Two kinds of email, two tools

| | Newsletter / promotions | Wholesale outreach |
|---|---|---|
| Who | People who **chose** to subscribe (site sign-ups, customers who ticked "send me emails") | Restaurants, delis and shops from the `leads/` lists |
| Tool | **Zoho Campaigns** | **Zoho Mail** (`info@`) or **Zoho CRM** email templates, sent one to one |
| Why | Bulk sends, sign-up forms, unsubscribe, reports | Zoho Campaigns doesn't allow cold, bought or scraped lists. Importing the Clay leads there risks the account being suspended |

UK rules (PECR/UK GDPR): marketing emails to individuals and sole traders need
opt-in consent. Business-to-business emails to a company address are allowed if
relevant, with a clear way to opt out. Every email names who it's from and includes
the business address.

---

## Part A: Zoho Campaigns (newsletter)

### 1. Sign up
1. Go to **campaigns.zoho.eu** and sign in with the **same Zoho account** (fudipeople@gmail.com),
   so it sits in the same EU organisation as your Mail.
2. Choose the **Free plan** to start. It covers a few thousand contacts and emails a month;
   check the current limits on the pricing page.
3. Organisation details: **Fudi People**, website **fudipeople.com**, and your **business postal
   address**. The address goes in every email footer, which the law requires; a PO box or
   registered office is fine.

### 2. Sender address
1. **Settings > Sender Addresses > Add**: `info@fudipeople.com`, display name **Kofi at Fudi People**.
2. Click the verification link Zoho sends to that mailbox (open it in Zoho Mail).

### 3. Authenticate the domain for bulk sending
Zoho Mail's DKIM covers your normal mail. Campaigns needs its **own** records, or
newsletters land in spam.
1. **Settings > Domain Authentication > fudipeople.com**. Zoho shows a **DKIM TXT record**
   and an **SPF include**.
2. Add them where the fudipeople.com DNS is managed (your domain registrar or web host's
   DNS panel, the same place you added Zoho Mail's MX records):
   - Add the new DKIM TXT record exactly as shown.
   - **Don't add a second SPF record.** Edit the existing one so it includes both, for
     example `v=spf1 include:zohomail.eu include:<Campaigns include> ~all`.
     Use the exact values Zoho shows.
   - If you don't have one yet, add **DMARC**: TXT record on host `_dmarc`, value
     `v=DMARC1; p=none; rua=mailto:info@fudipeople.com`.
3. Back in Campaigns, click **Verify**. It can take a few hours to go green.

### 4. Lists
**Contacts > Mailing Lists > Create**:
- `Spices of the World newsletter`: everyone who signs up on the site, encyclopedia or YouTube link.
- `Customers`: shop customers **who ticked the marketing box** at checkout. Import them as a CSV
  with columns email, first name, consent date and source.

Turn on **double opt-in** for both lists. Keep any other columns you'd like to use later,
such as favourite region (Africa / South Asia / East Asia).

### 5. Sign-up form
1. **Sign-up Forms > Create**, linked to the newsletter list, in brand colours (orange #E07610,
   maroon #6B1B1F, cream).
2. Wording: *"Get the story behind every spice. One email per episode, plus first dibs on new
   blends. Unsubscribe any time."*
3. Put it on:
   - **fudipeople.com** (WordPress): paste the form's embed code into a Custom HTML block on the
     home page and footer, or install the Zoho Campaigns WordPress plugin.
   - **The encyclopedia site**: a link to the form's hosted page.
   - **YouTube descriptions, pinned comments and Instagram bio**: the hosted form link.

### 6. Template
**Templates > Create**, using the drag-and-drop editor:
- Header: the Fudi People logo (`brand-assets/logo/`).
- Body: one image, story text, one clear button (*Watch the episode*, or *Get the blend*).
- Footer: Fudi People, your postal address, the unsubscribe link (Zoho adds it automatically),
  and Instagram / TikTok / YouTube icons.

Save it as **"Fudi People: episode email"** to reuse for every episode.

### 7. Welcome email (automation)
**Automation > Workflows > Create > "Welcome series"**, triggered when someone joins the
newsletter list:
1. Straight away: welcome email. The Makola Market story (in `../../email/2026-09-23-mokola-market-newsletter.md`)
   plus a link to the latest episode.
2. Optional, 3 days later: *"Three ways to use Yaji"*, linking to the shop.

Switch the workflow **on** once tested.

### 8. Send a campaign (repeat for each episode)
1. **Campaigns > Create > Regular Campaign**. Name it `Ep02 Yassa - 2026-12`.
2. Sender: Kofi at Fudi People <info@fudipeople.com>. Reply-to: the same.
3. **Subject + preview text**: write two subjects and use **A/B test** (send each to 20%, then
   the winner to the rest). Example drafts are in `../../email/2026-09-23-episode-01-yaji-newsletter.md`.
4. Content: start from your template and paste the story. Add UTM tags to links so the shop
   shows where sales came from, e.g.
   `https://fudipeople.com/?utm_source=zoho&utm_medium=email&utm_campaign=ep02`.
5. Recipients: the newsletter list.
6. **Send test** to fudipeople@gmail.com **and** info@. Check it on your phone, click every
   link, and check the spam check score.
7. **Schedule**: Tue to Thu, 7–8am or 12–1pm UK time; or 1 hour after the episode goes live.
8. Reports (after 48 hours): opens, clicks, unsubscribes, bounces. Remove hard bounces.

---

## Part B: Wholesale outreach (Zoho Mail / CRM)

1. **Zoho CRM > Leads > Import**: the CSVs in `../../leads/` (start with
   `2026-09-23-fudi-people-lead-list.csv`, High-confidence rows only). Map Company, Contact Name,
   Email, Phone, Website, Category.
2. **CRM > Settings > Templates > Email**: one short intro template per segment (African/Caribbean
   restaurants, Italian/pizza, delis/grocers). Each covers who you are, the farm in Sidcup, the
   chilli oil and blends, an offer of free samples, and a line such as *"Not for you? Just reply
   'no thanks' and I won't email again."*
3. Send **one by one** (or small batches of 10–20 a day) from the lead record, so it goes out from
   `info@` as a normal email.
4. Follow up once after 5–7 days with a *Tasks > follow-up*. Update **Lead Status**: Contacted >
   Replied > Samples sent > Customer / Not interested.
5. If the CRM trial ends, the free CRM edition (up to 3 users) keeps leads and templates; or send
   from Zoho Mail with the template saved as a signature/snippet.

---

## Checklist

- [ ] Zoho Campaigns signed up (EU), organisation address added
- [ ] Sender info@fudipeople.com verified
- [ ] Campaigns DKIM added, SPF merged, DMARC added, all verified
- [ ] Newsletter + Customers lists, double opt-in on
- [ ] Sign-up form live on fudipeople.com, encyclopedia, YouTube, Instagram bio
- [ ] Episode email template saved
- [ ] Welcome workflow live and tested
- [ ] First campaign (Episode 2) tested and scheduled
- [ ] Wholesale leads in CRM, intro templates written, first 10 sent
