# Keep every feedback note for ever (Tim, 1 Jan 2027)

Every note sent with the Feedback button is a row in the `feedback` table of the tracker's D1 database. The feedback code never
deletes one: "Mark done" only changes its `status`. `lessons/feedback.html` > **Trends and full log** shows all of them, whatever
their status. The notes and teachers' names are private: never copy them into this repository, which is public.

## The lock (run once in the Cloudflare dashboard, about 2 minutes)
It makes the database itself refuse to delete a note or change its words. Sending, Mark done and replies keep working.

1. dash.cloudflare.com > **Storage & Databases** > **D1 SQL Database** > the tracker's database > **Console**.
2. Paste this, press **Execute**:
```sql
CREATE TRIGGER IF NOT EXISTS feedback_keep BEFORE DELETE ON feedback BEGIN SELECT RAISE(ABORT, 'feedback is kept for ever'); END;
```
3. Paste this, press **Execute**:
```sql
CREATE TRIGGER IF NOT EXISTS feedback_same BEFORE UPDATE OF id, created_at, sent_at, type, lesson, grade, title, problem, problem_label, problem_text, tool, tags, kind, text, note, name, teacher, url, cid ON feedback BEGIN SELECT RAISE(ABORT, 'a note cannot be changed'); END;
```
4. Check: `SELECT name FROM sqlite_master WHERE type = 'trigger';` lists `feedback_keep` and `feedback_same`.

To take the lock off: `DROP TRIGGER feedback_keep;` and `DROP TRIGGER feedback_same;`. The lock does not stop someone with the
Cloudflare sign-in from deleting the whole table or database: press **CSV** on the Trends page now and then for a copy of your own.

## Past 2,000 notes
The tracker gives 2,000 notes at a time. `tracker/feedback.js` has a `before` option so the page can ask for older ones. The Worker needs that
line (`const before = ...`) pasted in before the log reaches 2,000. Until then the page says so if it cannot load them all. Nothing is lost.
