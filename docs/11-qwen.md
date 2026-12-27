# Qwen, QwenWork, and why this film was possible at all

**Qwen، QwenWork، و این‌که چرا این فیلم اصلاً ممکن شد**

A short, honest note about the tools — what they are, what they did here, and what I would tell someone who has never used them. Product names move fast; treat this as a snapshot from December 2026, not a datasheet.

---

## English

### The family

**Qwen** is Alibaba's model family. Its distinguishing feature is not a benchmark number; it is that the models are published **open-weight**, in many sizes — small ones that run on a laptop, large mixture-of-experts ones that compete directly with the closed frontier. When an open model is roughly as good, you get to choose on price, privacy, and control instead of on lock-in.

The family has grown from text into multimodal work: image and video understanding, tool use, coding, and long-horizon task execution. Qwen3.6 is a mixture-of-experts generation with agentic coding; Qwen3.7-Max is positioned as an agent foundation; Qwen3.7-Plus is a multimodal agent model that can look at a frame, call a tool, and check its own result.

That last sentence is the whole reason this repository exists. **A model that can look at a frame is a model you can direct visually.**

### The products, in plain terms

| product | what it is | where it fits |
|---|---|---|
| **Qwen app / Qwen Chat** | the consumer chat app at qwen.ai, free to use | trying things, writing, quick questions |
| **Qwen Studio** | an experimentation space for research, documents, coding, web work, multi-step tasks | designing a workflow before you build it |
| **QwenWork** | the agentic workplace app: files, data, connectors, scheduled tasks, a computer it can operate | doing the work, not just talking about it |
| **Model Studio** | the API platform for building your own thing on Qwen models | when you outgrow the app |

QwenWork 2.0 added the pieces that matter for a job like this one: voice input for dictating a brief, connectors to outside apps, a cloud computer, remote control of your own machine, and scheduled tasks that run without you.

### What it did on this film

Not "generate a video". Concretely:

- held a **2494-frame** plan and refused to let it drift by a third of a second;
- wrote and rewrote the Python renderer that pushes frames into ffmpeg;
- measured the music duck instead of guessing at it (9.3 dB → 4.3 dB);
- rebuilt a watermark out of the sky, frame by frame, instead of blurring it;
- looked at still frames, found a seam and a vanishing logo, and fixed the causes;
- refused to blind-retry a failed video job, because an unknown outcome can bill twice;
- wrote the failure log, the documentation, and — at the end — proposed **its own next skills**.

That last one is the part I did not expect. After the work was done, the panel offered five procedures it had learned from the session, each with a **Create** button. You are not stuck with the model you were given; it can read its own work and keep the lesson. See [`09-skills.md`](09-skills.md).

### Why "free" matters more than it sounds

The Qwen app is free to use, and QwenWork opened with free access for individuals. That changes who can make things. A student in Semnan with a laptop and no budget is not blocked by a $200/month seat; the barrier becomes the idea and the judgement, which were always the real work anyway.

I am not claiming it will stay free forever. I am saying that this film was made inside that window, and that windows like this are how a generation of makers finds out what they are good at.

### What I would tell a beginner

1. Use the **app** first. Ask it to write, to explain, to plan. Get used to talking to it in full sentences.
2. Then use **QwenWork** for something real: a report, a spreadsheet, a small script. Watch how it reacts when you say "that's wrong, here's why".
3. Then point it at something creative — and notice that the hard part is no longer the tool. It is knowing what a good frame looks like.

**فارسی:** اول از اپ Qwen استفاده کنید؛ برای نوشتن، توضیح دادن، برنامه‌ریزی. بعد QwenWork را برای یک کار واقعی به کار ببرید و ببینید وقتی می‌گویید «این غلط است، دلیلش این است» چه می‌کند. بعد سراغ کار خلاقانه بروید — و متوجه می‌شوید بخش سخت دیگر ابزار نیست؛ این است که بدانید یک فریم خوب چه شکلی است.

### Sources and honesty

The product descriptions above come from Alibaba Cloud's own documentation and blog posts (Qwen Studio, QwenWork 2.0, Qwen3.6/3.7 model positioning), read in December 2026. I have not benchmarked them myself; the only benchmark in this repository is a film that plays.

**فارسی:** توصیف‌های بالا از مستندات و وبلاگ خودِ علی‌بابا کلود آمده‌اند (Qwen Studio، QwenWork 2.0، جایگاه مدل‌های Qwen3.6 و 3.7) و در دسامبر ۲۰۲۶ خوانده شده‌اند. من خودم بنچمارک نگرفته‌ام؛ تنها بنچمارک این مخزن، فیلمی است که پخش می‌شود.