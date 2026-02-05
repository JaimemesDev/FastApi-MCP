from datetime import datetime
from fastapi import FastAPI, HTTPException
from Domain.Models.Note.Note import Note, create
from fastapi_mcp import FastApiMCP

app = FastAPI()

notes = [
    create(1, "Meeting notes", "Discussed Q1 goals and team capacity.", datetime(2025, 1, 5, 9, 0), datetime(2024, 1, 5, 10, 30)),
    create(2, "Shopping list", "Milk, eggs, bread, coffee, olive oil.", datetime(2022, 1, 8, 14, 15), datetime(2024, 1, 8, 14, 20)),
    create(3, "Book ideas", "Sci-fi novel about time loops. Non-fiction on ancient Rome.", datetime(2025, 1, 12, 20, 0), datetime(2024, 2, 1, 11, 0)),
    create(4, "Project Alpha", "Initial scope: auth, dashboard, reports. Deadline March 15.", datetime(2022, 1, 15, 8, 0), datetime(2024, 1, 28, 16, 45)),
    create(5, "Quick reminder", "Call dentist tomorrow at 9am.", datetime(2024, 1, 18, 18, 30), datetime(2024, 1, 18, 18, 30)),
    create(6, "Recipe: Pasta", "Boil water, salt, cook spaghetti 10 min. Sauce: garlic, tomatoes, basil.", datetime(2024, 1, 20, 12, 0), datetime(2024, 1, 22, 19, 0)),
    create(7, "Travel plans", "Flight to Barcelona March 10. Hotel TBD. Pack adapters.", datetime(2024, 1, 22, 10, 0), datetime(2024, 1, 30, 14, 22)),
    create(8, "Learning goals 2024", "Finish FastAPI course. Learn Rust basics. Read 24 books.", datetime(2024, 1, 1, 0, 5), datetime(2024, 2, 3, 9, 15)),
    create(9, "Bug #447", "Repro: login with expired token returns 500. Fix in AuthMiddleware.", datetime(2024, 1, 25, 11, 20), datetime(2024, 1, 26, 17, 0)),
    create(10, "Birthday list", "Mom: March 5. Dad: July 12. Sister: Nov 20. Get cards early.", datetime(2024, 1, 10, 9, 0), datetime(2024, 1, 10, 9, 5)),
    create(11, "Gym routine", "Mon: legs. Wed: upper. Fri: core + cardio. Track weights in app.", datetime(2025, 1, 14, 7, 0), datetime(2024, 1, 29, 7, 30)),
    create(12, "Quote", "The only way to do great work is to love what you do. — Steve Jobs", datetime(2022, 1, 3, 15, 45), datetime(2024, 1, 3, 15, 45)),
    create(13, "API keys", "Stripe: sk_live_*** (rotate Q2). SendGrid: SG.*** (ok until June).", datetime(2022, 1, 7, 13, 0), datetime(2024, 1, 20, 10, 0)),
    create(14, "Weekend tasks", "Mow lawn. Fix leaky tap. Return package to Amazon.", datetime(2024, 2, 2, 8, 0), datetime(2024, 2, 2, 8, 10)),
    create(15, "Movie watchlist", "Dune 2, Oppenheimer, Past Lives, The Holdovers.", datetime(2025, 1, 19, 21, 0), datetime(2024, 2, 4, 20, 0)),
    create(16, "Standup notes", "Shipped auth fix. Blocked on API rate limits. Need design review.", datetime(2024, 2, 4, 9, 30), datetime(2024, 2, 4, 9, 35)),
    create(17, "Passwords (secure)", "Use manager only. Master pwd in vault. 2FA on critical accounts.", datetime(2024, 1, 6, 16, 0), datetime(2024, 1, 6, 16, 0)),
    create(18, "Garden plan", "Spring: tomatoes, basil, peppers. Order seeds by Feb 15.", datetime(2022, 1, 27, 11, 0), datetime(2024, 2, 1, 12, 0)),
    create(19, "Interview prep", "Review system design. Practice behavioral. Company research: values, product.", datetime(2024, 1, 30, 18, 0), datetime(2024, 2, 5, 8, 0)),
    create(20, "House chores", "Vacuum Sat. Laundry Sun. Groceries Tue. Clean bathroom Thu.", datetime(2022, 2, 1, 7, 0), datetime(2024, 2, 3, 19, 0)),
    create(21, "Ideas backlog", "Dark mode toggle. Export to PDF. Keyboard shortcuts. Mobile layout.", datetime(2025, 1, 11, 14, 30), datetime(2024, 1, 25, 11, 0)),
    create(22, "Contact: plumber", "J. Smith, 555-0123. Came Jan 15 for sink. Good rate, rebook if needed.", datetime(2024, 1, 15, 17, 0), datetime(2024, 1, 15, 17, 5)),
]

# CRUD Actions
@app.post("/notes", operation_id="create_note")
async def create_note(note: Note) -> str:
    note.CreatedAt = datetime.now()
    notes.append(note)
    return f"{note.Id}"

@app.get("/notes", response_model=list[Note], operation_id="get_notes")
async def get_all_notes():
    return notes

@app.get("/notes/{note_id}", response_model=Note)
async def get_note_by_id(note_id: int) -> Note:
    requested_note = next((note for note in notes if note.Id == note_id), None)
    if requested_note is None:
        raise HTTPException(status_code=404, detail="Note not found")

    return requested_note

@app.put("/notes/{note_id}")
async def update_note(note_id: int, note:Note) -> str:
    requested_note = next((note for note in notes if note.Id == note_id), None)
    if requested_note is None:
        raise HTTPException(status_code=404, detail="Note not found")

    requested_note.Title = note.Title
    requested_note.Description = note.Description
    requested_note.UpdatedAt = datetime.now()

    return requested_note.Id

@app.delete("/notes/{note_id}")
async def delete_note(note_id: int) -> int:
    requested_note = next((note for note in notes if note.Id == note_id), None)
    if requested_note is None:
        raise HTTPException(status_code=404, detail="Note not found")

    notes.remove(requested_note)

    return note_id

mcp = FastApiMCP(
    app,
    include_operations=["get_notes", "create_note"],)
mcp.mount_http()