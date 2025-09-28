import reflex as rx
from typing import TypedDict


class Profile(TypedDict):
    id: int
    name: str
    age: int
    gender: str
    religion: str
    location: str
    bio: str
    image_url: str
    interests: list[str]


class ProfileState(rx.State):
    """State to manage user profiles and search functionality."""

    profiles: list[Profile] = [
        {
            "id": 1,
            "name": "Priya Sharma",
            "age": 28,
            "gender": "Female",
            "religion": "Hindu",
            "location": "Mumbai, India",
            "bio": "Software Engineer, loves hiking and exploring new cafes. Looking for a partner with a good sense of humor.",
            "image_url": "https://api.dicebear.com/9.x/initials/svg?seed=Priya%20Sharma",
            "interests": ["Travel", "Reading", "Music"],
        },
        {
            "id": 2,
            "name": "Rohan Patel",
            "age": 31,
            "gender": "Male",
            "religion": "Hindu",
            "location": "Delhi, India",
            "bio": "Doctor who enjoys photography and cooking. Seeking a meaningful connection.",
            "image_url": "https://api.dicebear.com/9.x/initials/svg?seed=Rohan%20Patel",
            "interests": ["Photography", "Cooking", "Movies"],
        },
        {
            "id": 3,
            "name": "Aisha Khan",
            "age": 26,
            "gender": "Female",
            "religion": "Muslim",
            "location": "Bangalore, India",
            "bio": "Graphic Designer, passionate about art and culture. Believes in living life to the fullest.",
            "image_url": "https://api.dicebear.com/9.x/initials/svg?seed=Aisha%20Khan",
            "interests": ["Art", "Dance", "Food"],
        },
        {
            "id": 4,
            "name": "Siddharth Singh",
            "age": 34,
            "gender": "Male",
            "religion": "Sikh",
            "location": "Chandigarh, India",
            "bio": "Businessman with a passion for fitness and adventure sports. Looking for a compatible partner.",
            "image_url": "https://api.dicebear.com/9.x/initials/svg?seed=Siddharth%20Singh",
            "interests": ["Fitness", "Adventure", "Business"],
        },
        {
            "id": 5,
            "name": "Meera Menon",
            "age": 29,
            "gender": "Female",
            "religion": "Hindu",
            "location": "Chennai, India",
            "bio": "Classical dancer and teacher. Values tradition and family. Enjoys long conversations.",
            "image_url": "https://api.dicebear.com/9.x/initials/svg?seed=Meera%20Menon",
            "interests": ["Dance", "Spirituality", "Teaching"],
        },
        {
            "id": 6,
            "name": "Arjun Verma",
            "age": 30,
            "gender": "Male",
            "religion": "Hindu",
            "location": "Pune, India",
            "bio": "Architect who loves to travel and read. Searching for an intellectual and emotional connection.",
            "image_url": "https://api.dicebear.com/9.x/initials/svg?seed=Arjun%20Verma",
            "interests": ["Architecture", "Books", "Travel"],
        },
    ]
    testimonials: list[dict[str, str]] = [
        {
            "name": "Sneha & Rahul",
            "story": "We found each other through this platform and couldn't be happier. The connection was instant. Thank you for making it possible!",
            "image": "https://api.dicebear.com/9.x/notionists/svg?seed=Sneha",
        },
        {
            "name": "Anjali & Vikram",
            "story": "A beautiful journey that started with a simple 'hello'. We are getting married next month! Highly recommended.",
            "image": "https://api.dicebear.com/9.x/notionists/svg?seed=Anjali",
        },
        {
            "name": "Fatima & Ali",
            "story": "Finding a life partner who shares your values is rare. We are so grateful to have found that here.",
            "image": "https://api.dicebear.com/9.x/notionists/svg?seed=Fatima",
        },
    ]
    search_gender: str = "Female"
    search_age_from: str = "25"
    search_age_to: str = "35"
    search_religion: str = "Hindu"

    @rx.event
    def set_search_gender(self, gender: str):
        self.search_gender = gender

    @rx.event
    def set_search_age_from(self, age: str):
        self.search_age_from = age

    @rx.event
    def set_search_age_to(self, age: str):
        self.search_age_to = age

    @rx.event
    def set_search_religion(self, religion: str):
        self.search_religion = religion