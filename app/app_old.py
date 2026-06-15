from fastapi import FastAPI, HTTPException
from app.schemas import PostCreate, PostResponse
from app.db import Post, create_db_and_tables, get_async_session
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)


text_posts = {1: {"TITLE": "Morning Coffee", "CONTENT": "Nothing beats a fresh brew to start the day right."},
            2: {"TITLE": "Learning Python", "CONTENT": "Finally understand how list comprehensions work!"},
            3: {"TITLE": "Weekend Plans", "CONTENT": "Going hiking in the mountains. Can't wait to disconnect from the screens."},
            4: {"TITLE": "Movie Review", "CONTENT": "Just saw the new sci-fi flick. The visual effects were stunning, but the plot was meh."},
            5: {"TITLE": "Productivity Hack", "CONTENT": "The Pomodoro technique has completely changed how I study."},
            6: {"TITLE": "Gardening Update", "CONTENT": "The cherry tomatoes are finally starting to ripen on the vine."},
            7: {"TITLE": "Random Thought", "CONTENT": "If a tomato is a fruit, does that make ketchup a smoothie?"},
            8: {"TITLE": "Baking Disaster", "CONTENT": "Tried making sourdough bread today. Ended up with a very dense brick."},
            9: {"TITLE": "Tech News", "CONTENT": "Another major OS update dropped today. Remember to back up your data!"},
            10: {"TITLE": "Midnight Snack", "CONTENT": "Peanut butter and jelly sandwiches hit entirely different at 2 AM."}
}

# get posts
@app.get("/posts")
def get_all_posts(limit: int = None):
    if limit:
        return list(text_posts.values())[:limit]
    return text_posts

# get posts by id
@app.get("/posts/{id}")
def get_posts_by_id(id: int) -> PostResponse:
    if id not in text_posts:
        raise HTTPException(status_code=404, details="Post Not Found")
    return text_posts[id]

# post a post
@app.post("/posts")
def create_post(post: PostCreate) -> PostResponse:
    new_post = {"TITLE": post.title, "CONTENT": post.content}
    text_posts[max(text_posts.keys()) + 1] = new_post
    return new_post
