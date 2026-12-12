# Prompts that worked

Day 2 practice (Sat 12 Dec 2026). Every prompt uses the three-part framework from Claude 101: **Stage** (context), **Task** (what to produce), **Rules** (format, tone, limits).

| # | Task | My score | Key lesson |
|---|------|----------|------------|
| 1 | Customer reply (BaviSai) | 7/10 | Paste the customer's real message; resolve gaps (3,000 bricks vs vehicle capacity) |
| 2 | AB-400 concept explainer | 8/10 | Name the exact topic (Dataverse security roles) and one scenario |
| 3 | LinkedIn headline | 6/10 | Use the platform's unit: 220 characters, not words |
| 4 | Explain code | 7/10 | Chat can't open my files: paste the code |
| 5 | Upwork proposal | 8/10 | Say who I am; no fake claims; set word limit and bid |
| 6 | Summarise a PDF | 6/10 | State the purpose; attach the file; ask for page numbers |
| 7 | Brainstorm project ideas | 7/10 | Fill every blank: what "best" means for me |
| 8 | Rewrite a message | 7/10 | "Keep every fact and number exactly the same" |
| 9 | Ask me questions first | 8/10 | Add "Wait for my answers" and make questions multiple choice |
| 10 | Check Claude's answer | 6/10 | Never let Claude invent sources; ask for confidence levels |

---

## 1. Customer reply (BaviSai Bricks)

```
[Stage] You are the marketing executive of BaviSai Bricks & Blocks, a fly ash brick manufacturer. A valued customer, a civil engineer and builder, sent this WhatsApp message: "What's the price for 3,000 fly ash bricks delivered to a site 15 km away? Need them by next week."
Facts: Rs 7 per brick + Rs 1.50 per brick transport. A tractor carries 2,500 bricks and a lorry carries 5,000. For 3,000 bricks, offer either 1 lorry trip or 2 tractor trips. Bricks are 30-day water cured. We have enough stock to deliver on time.
[Task] Write a WhatsApp reply that gives the price, asks their transport choice, and asks for the delivery date, site location, invoice address and confirmed quantity, so we can send a formal quotation.
[Rules] Very humble and polite. English first, then the same message in Tamil. About 60 words per language. Simple, respectful Tamil. No emojis. End with our thanks.
```
**Why it worked:** includes the customer's real request, every fact, and a fix for the quantity gap.

## 2. AB-400 concept explainer

```
[Stage] I'm a beginner preparing for Microsoft AB-400 (Power Platform Developer). You are an expert Microsoft trainer.
[Task] Explain Dataverse security roles: privileges, access levels, business units and teams. Use one example throughout: a sales app used by a sales manager and two salespeople.
[Rules] Simple English, about 250 words. Start with a text-tree mind map. End with 3 self-check questions, with answers listed separately at the very end.
```
**Why it worked:** a precise topic, one consistent scenario, and answers hidden for self-testing.

## 3. LinkedIn headline

```
[Stage] You are a LinkedIn branding expert for tech recruiters in India. I'm a developer with [X] years of experience in [.NET / C# / Python]. I'm preparing for Microsoft AB-400 (Power Platform Developer) and building projects with the Claude API and MCP.
[Task] Write 5 LinkedIn headline options targeting Power Platform Developer and GenAI / AI Automation Developer roles.
[Rules] Each under 220 characters. Professional, crisp, keyword-rich for recruiter search. Format "Role | Skills | Value". Don't use "aspiring" or "learning". Give each a one-line note on who it suits best.
```
**Why it worked:** correct character limit, target roles named, and options to choose from.

## 4. Explain code

```
[Stage] I'm new to Python's Anthropic SDK. You are an expert trainer. Here is my file first_call.py:
(paste the code here)
[Task] Explain it line by line, then explain what I'd change to (a) make the reply longer and (b) make it more creative.
[Rules] Simple English. Number each explanation to match the line. Add a small text diagram of the request-and-response flow. Finish with one modified version of the code showing both changes.
```
**Why it worked:** the code is in the prompt, and the request names exactly what to explain.

## 5. Upwork proposal

```
[Stage] You are an expert Upwork proposal writer. I'm new on Upwork: a developer who builds chatbots with the Claude API, Python and document Q&A. I have no Upwork reviews yet, so don't invent clients, reviews or past results. Job: "Need a chatbot for my coaching centre's website to answer student FAQs about courses, fees and timings. Budget $150."
[Task] Write a proposal: the first 2 sentences show I understood their exact problem; then a short plan, 2 milestones totalling $150, one smart question, and my availability.
[Rules] 150-180 words. Friendly, humble, professional English. Don't open with "Dear Sir, I hope you are well". Delivery in 5 days. I work 10 am-7 pm IST. End with thanks.
```
**Why it worked:** honest about experience, a hook in the preview lines, and milestones that add up.

## 6. Summarise a PDF

```
[Stage] I'm preparing for Microsoft AB-400 (Power Platform Developer). You are an expert Microsoft trainer. The attached PDF is my study material on [topic].
[Task] Summarise it as the 5 points most likely to be tested in the exam. Then list 2 common exam traps and give me 3 quick quiz questions, with answers at the end.
[Rules] Clear, simple English. Each point in 2 sentences or fewer, with its page number. Start with a text-tree mind map. Use only what's in the PDF; if something isn't covered, say so.
```
**Why it worked:** the purpose decides what's kept, and page numbers make it checkable.

## 7. Brainstorm project ideas

```
[Stage] I'm a developer learning the Claude API. I'm building my first project: a Document Q&A assistant where a user uploads PDFs and asks questions about them. I have 3 weeks, 80 minutes a day.
[Task] Suggest 6 ideas for what kind of documents it should work with. Rank them from best to worst.
[Rules] The best idea should: (1) be useful to small businesses in India, (2) be possible for a beginner, (3) be something I can show recruiters and later sell to clients. One line on why for each.
```
**Why it worked:** clear ranking criteria, so "best" means best for me. Chosen: GST invoice assistant.

## 8. Rewrite a message

```
[Stage] You are a polite marketing executive who writes excellent WhatsApp messages. The reader is a valued customer, a civil engineer and builder. My draft:
"(paste message)"
[Task] Rewrite it to sound more polite and respectful. Give 2 versions.
[Rules] Keep every fact and number exactly the same. Under 70 words. Warm opening, soft requests ("kindly", "at your convenience"). No emojis.
```
**Why it worked:** protects prices and facts, caps the length, and gives options.

## 9. Ask me questions first

```
[Stage] I'm a developer learning the Claude API with Python. You are an expert software project planner. My project: a GST Invoice Assistant where users upload invoice PDFs and ask questions such as "total GST paid in November?". I have 3 weeks, 80 minutes a day. It's for my portfolio and later for selling to small businesses.
[Task] First ask me 5 questions, each with multiple-choice options. Wait for my answers. Then make the plan.
[Rules] The plan should include a week-by-week timeline diagram, features in priority order, and a "done" checklist for each week.
```
**Why it worked:** Claude gathers what it needs before planning, and the answers take seconds.

## 10. Check Claude's answer (Discernment)

```
[Stage] Review your last answer critically. I'll use it to [study for AB-400 / send to a client], so accuracy matters.
[Task] Check each claim. Strike through anything wrong or unsupported, and explain why. Then give a corrected version.
[Rules] Mark each claim High, Medium or Low confidence. If web search is on, give real source links. If not, say "not verified". Never invent a source.
```
**Why it worked:** it asks for evidence without inviting made-up references.
