import reflex as rx
from app.states.profile_state import ProfileState
from app.components.navbar import navbar
from app.components.hero import hero_section
from app.components.profile_card import profile_card
from app.components.footer import footer


def featured_profiles_section() -> rx.Component:
    """A section to display featured profiles."""
    return rx.el.section(
        rx.el.div(
            rx.el.h2(
                "Featured Profiles",
                class_name="text-3xl font-bold text-gray-800 text-center",
            ),
            rx.el.p(
                "Meet some of our members who are looking for their life partner.",
                class_name="mt-2 text-center text-gray-600",
            ),
            rx.el.div(
                rx.foreach(ProfileState.profiles, profile_card),
                class_name="mt-12 grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8",
            ),
            class_name="container mx-auto py-20 px-4",
        ),
        class_name="bg-white",
    )


def testimonials_section() -> rx.Component:
    """A section for user testimonials."""
    return rx.el.section(
        rx.el.div(
            rx.el.h2(
                "Happy Stories",
                class_name="text-3xl font-bold text-gray-800 text-center",
            ),
            rx.el.p(
                "Read the success stories from couples who found love on SoulMates.",
                class_name="mt-2 text-center text-gray-600 mb-12",
            ),
            rx.el.div(
                rx.foreach(
                    ProfileState.testimonials,
                    lambda testimonial: rx.el.div(
                        rx.el.div(
                            rx.image(
                                src=testimonial["image"],
                                class_name="w-16 h-16 rounded-full mx-auto",
                            ),
                            rx.el.p(
                                f'''"{testimonial['story']}"''',
                                class_name="text-gray-600 mt-4 italic",
                            ),
                            rx.el.p(
                                f"- {testimonial['name']}",
                                class_name="font-semibold text-emerald-600 mt-4",
                            ),
                            class_name="text-center p-8",
                        ),
                        class_name="bg-white rounded-xl shadow-md border border-gray-100",
                    ),
                ),
                class_name="grid grid-cols-1 md:grid-cols-3 gap-8",
            ),
            class_name="container mx-auto py-20 px-4",
            id="testimonials",
        ),
        class_name="bg-emerald-50",
    )


def index() -> rx.Component:
    """The main index page of the application."""
    return rx.el.main(
        navbar(),
        hero_section(),
        featured_profiles_section(),
        testimonials_section(),
        footer(),
        class_name="font-['Lora'] bg-white",
    )


app = rx.App(
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Lora:wght@400;500;600;700&display=swap",
            rel="stylesheet",
        ),
    ],
)
app.add_page(index)