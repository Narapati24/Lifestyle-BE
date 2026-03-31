from fastapi import FastAPI, HTTPException
from app.schemas import PostCreate

app = FastAPI()

text_post = {1: {"title": "Quotte", "content": "Programs must bbe written for people to rread, and only incidentally for machines to execute."},
             2: {"title": "Mini Announcement", "content": "We are launching our new product next week! Stay tuned for more details."},
             3: {"title": "Event Invitation", "content": "Join us for our annual company picnic on Saturday, June 15th at Central Park. Food and fun for the whole family!"},
             4: {"title": "Job Opening", "content": "We are hiring a software engineer with experience in Python and FastAPI. Apply now to join our dynamic team!"},
             5: {"title": "Product Update", "content": "Our latest software update includes new features and improvements to enhance your user experience. Check it out now!"},
             6: {"title": "Customer Testimonial", "content": "I have been using this product for a month now and it has exceeded my expectations. Highly recommend it to anyone looking for a reliable solution."},
              7: {"title": "Industry News", "content": "The tech industry is rapidly evolving with new advancements in AI and machine learning. Stay informed with our latest news and insights."},
              8: {"title": "Company Milestone", "content": "We are proud to announce that we have reached 1 million users! Thank you for your support and trust in our product."},
              9: {"title": "Community Engagement", "content": "We value our community and encourage you to share your feedback and ideas with us. Together, we can create a better product for everyone."},
              10: {"title": "Special Offer", "content": "For a limited time, we are offering a 20% discount on all our products. Use code SAVE20 at checkout to take advantage of this exclusive deal!"}}

@app.get("/posts")
def get_all_posts(limit: int = None):
    if limit:
        return list(text_post.values())[:limit]
    return text_post

@app.get("/posts/{id}")
def get_post(id: int):
    if id not in text_post:
        raise HTTPException(status_code=404, detail="Post not found")
    return text_post.get(id)

@app.post("/posts")
def create_post(post: PostCreate):
    new_post = {"title": post.title, "content": post.content}
    text_post[max(text_post.keys()) + 1] = new_post
    return new_post