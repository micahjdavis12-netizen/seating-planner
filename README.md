# Seating Planner

Wedding dinner seating planner: round, rectangle, square, oval and head tables in real sizes, drag-and-drop guest seating, guest import, saved layouts and printable summaries.

Live: https://micahjdavis12-netizen.github.io/seating-planner/

Run locally: `python3 -m http.server 5174` and open http://localhost:5174

## Shared save

The plan is saved to Firebase Firestore (project `seating-planner-45663`, document `plans/main`) so every device that opens the link sees the same plan. Add `?plan=name` to the link to work on a separate shared plan. Anyone with the link can view and edit.
