
user_id = sp.current_user()["id"]

playlist = sp.user_playlist_create(
    user = user_id,
    name = f"{date} BillBoard 100",
    public = False
)

print(playlist['id'])