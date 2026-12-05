# 🤖 Welcome to BotBench

BotBench S3 is a robotics board with a computer chip (an ESP32) and lots of parts on it: a screen, colour lights, a buzzer, motors, buttons and sensors.

**You don't need to know how to code.** You tell an AI helper what you want the board to do, in your own words. The AI writes the code, and you put it on your board with one click. If something doesn't work, you tell the AI what happened and it fixes it.

## 👉 Start here

**Easier to read:** the same guide as a web page, which also fills in your own links: **[mustangwayrobots.github.io/BotBench/start](https://mustangwayrobots.github.io/BotBench/start/)**

**This page is your guide.** The address is **github.com/mustangwayrobots/BotBench**. Work down it one step at a time, with a club helper.

- **Keep this page open.** When a step has a link, hold **Ctrl** (on a Chromebook too) and click it, so it opens in a new tab. Come back to this tab for the next step.
- **Steps 1 and 2 can be done at home** before your first club session. They only need an email address.
- You only do Steps 1 to 8 once. After that, every session starts at **Every time**, further down.
- **Already made your own copy?** This same guide is in your copy too. Skip Step 3 and carry on from where you stopped.

---

## What you need

- A **Chromebook or computer with Chrome** (or Edge). Safari and Firefox can't talk to the board.
- Your **BotBench board** and its **USB cable**.
- An **email address** you can open. You must be **13 or older** to have a GitHub account.

---

## Step 1: Make a GitHub account

GitHub is the website where your projects are saved and turned into firmware for the board.

1. Go to **[github.com/signup](https://github.com/signup)**.
2. Click **Continue with Google** and pick your **school Google account**. Then you don't need a new password: you sign in to GitHub with your school login.
   *(If that doesn't work at your school, sign up with your email and a new password instead, and write the password somewhere safe.)*
3. Pick a **username**. Don't use your full real name; something like `sam-builds-bots` is good.
4. Write your username down. You'll need it for your firmware page.
5. Come back to this page for Step 2.

## Step 2: Turn on the AI helper (GitHub Copilot)

1. Go to **[github.com/copilot](https://github.com/copilot)** while signed in.
2. If it asks, click to **start using Copilot Free**.

> **Club helpers:** students who are verified with GitHub Education can get the free *Copilot Student* plan instead, which may allow more questions per month. See [docs/for-club-leaders.md](docs/for-club-leaders.md).

## Step 3: Make your own copy of BotBench

You get your own copy of this project, where your work is saved.

1. Click **[Make my copy](https://github.com/new?template_name=BotBench&template_owner=mustangwayrobots)**. (Or click the green **Use this template** button at the top of this page, then **Create a new repository**.)
2. **Repository name:** type `botbench`.
3. Leave it **Public**. Your firmware page only works on public copies, so **never put your full name, address or photos of yourself in it**.
4. Click **Create repository**.

You now have your own copy at `github.com/YOUR-USERNAME/botbench`. GitHub starts building your first firmware straight away.

## Step 4: Start the AI chat

1. On your copy's page, click the green **Code** button, then the **Codespaces** tab, then **Create codespace on main**.
2. A new tab opens. **The first time, it takes about 5 minutes** to get the board tools ready. Leave it loading, go back to your copy's tab, and do Step 5 while you wait.

## Step 5: Turn on your firmware page (while the chat loads)

Your firmware page is a website that lists everything you've built, so you can put it on the board.

1. In your copy, click **Settings** (top of the page, the ⚙️ tab).
2. On the left, click **Pages**.
3. Under **Branch**, pick **gh-pages** (not *main*), leave **/ (root)**, and click **Save**.
   *If gh-pages isn't in the list yet, GitHub is still making your first firmware. Wait a minute and reload the page.*
4. After a minute your page is at **`https://YOUR-USERNAME.github.io/botbench/`** (your username in small letters). Bookmark it! If it shows this welcome text instead of a firmware list, the branch is set to *main*: change it to **gh-pages**.

## Step 6: Meet the AI

1. Go back to the codespace tab. When it's ready, there's a **Chat** panel on the right.
2. Click the **⤢ maximise** button at the top-right corner of the Chat panel, so the chat fills the screen. **Ignore everything else.** The AI looks after the code and files for you.
3. Type `hi` and click the **↑ send arrow** (bottom-right of the chat box). If Enter doesn't send, the arrow always does. If it asks you to sign in or to turn on Copilot, say yes.
4. Leave the chat settings as they are (*Interactive*, *Manual permissions*). "Manual permissions" means the AI asks before it does some things: click **Allow** when it does.

## Step 7: Your first project

Copy this into the chat, change the name and colour, and press Enter:

> Make a project called **hello-me** that shows my name, **Sam**, on the screen and lights the LED ring **green**. Then publish it.

The AI will write the code, check it, and publish it. When it asks to run a command, click **Allow** (or **Continue**).

## Step 8: Put it on your board

1. Plug your BotBench into the computer.
2. About 2 minutes after the AI says it's published, open your firmware page: `https://YOUR-USERNAME.github.io/botbench/`
3. Your newest firmware is at the top of the list. Click **Put it on my board**.
4. Pick the port in the list (it often says *USB JTAG/serial* or *ESP32-S3*), click **Connect**, then **Install**.
5. Wait about 30 seconds. The board restarts and runs your project. 🎉

**Stuck?** Hold **BOOT** on the ESP32, press and let go of **RESET**, let go of **BOOT**, and try again. The firmware page has these steps too.

---

## Every time

1. Go to **[github.com/codespaces](https://github.com/codespaces)** and click your **botbench** codespace to open the chat again. Click **⤢** on the Chat panel to make it big.
2. Ask for the next thing. Be exact: numbers, colours, which button. *"When I press Button 1, turn the servo to 35 degrees and beep."*
3. Open your firmware page, pick it, and put it on the board.
4. Test it. If it's not right, tell the AI exactly what you saw: *"The servo moved but there was no beep."*
5. Ask the AI **why** sometimes: *"Explain in simple words how the button makes the servo move."*

When you finish, close the browser tab. The codespace stops by itself after a while. (Free accounts get about 60 hours a month of codespace time.)

## Coming back days later

Your work is saved on GitHub, so nothing is lost when you close the tab.

1. Go to **[github.com/codespaces](https://github.com/codespaces)** and click your **botbench** codespace. (If it's gone, which happens after 30 days unused, open your copy and make a new one with **Code → Codespaces → Create codespace on main**. Your projects are all still there.)
2. Tell the AI which project: *"Let's keep working on hello-me. Now make the ring flash when I press Button 1."*
3. Not sure of the name? Ask: *"What projects do I have?"*
4. Want an older version back? Every firmware on your firmware page shows a **version code**. Tell the AI: *"Go back to version a1b2c3d of hello-me."*

## Tidying up

Just ask the AI. It checks with you before deleting anything.

- *"Rename hello-me to name-badge."*
- *"Archive the servo-test project."* (Put away, not deleted. You can ask for it back.)
- *"Take the old hello-me firmware off my firmware page."*

## Showing your teacher

Every firmware you've ever published stays on your firmware page, newest at the top. To show your work, open the page, pick a project from the **Project** list (or scroll the firmware list), and put it on the board.

## Ideas to try

| Level | Try asking for |
|---|---|
| Make it react | "Each button plays a different note and changes the ring colour." |
| Make it move | "Turn the stepper half a turn every time I press the bump switch." |
| Make it sense | "Show the distance in centimetres on the screen and beep faster as my hand gets closer." |
| Put it together | "Make a door lock: when I tap the right RFID card the servo opens and the ring goes green." |
| Your own robot | "I found this robot online [link]. Which of my BotBench parts does it need, and how would I wire them to my own ESP32?" |

---

**For club leaders and helpers:** see [docs/for-club-leaders.md](docs/for-club-leaders.md) for setup, school IT checks, and how the system works. The full design is in [docs/student-workflow-fsd.md](docs/student-workflow-fsd.md).
