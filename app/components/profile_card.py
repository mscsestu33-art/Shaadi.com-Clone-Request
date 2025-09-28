import reflex as rx
from app.states.profile_state import Profile


def profile_card(profile: Profile) -> rx.Component:
    """A card to display a user profile summary."""
    return rx.el.div(
        rx.el.div(
            rx.image(
                src=profile["image_url"],
                alt=profile["name"],
                class_name="w-full h-48 object-cover",
            ),
            class_name="relative overflow-hidden rounded-t-xl",
        ),
        rx.el.div(
            rx.el.h3(profile["name"], class_name="text-lg font-bold text-gray-800"),
            rx.el.p(
                f"{profile['age']} years, {profile['religion']}",
                class_name="text-sm text-gray-500",
            ),
            rx.el.p(
                f"{profile['location']}",
                class_name="text-sm font-medium text-gray-600 mt-1",
            ),
            rx.el.div(
                rx.foreach(
                    profile["interests"],
                    lambda interest: rx.el.span(
                        interest,
                        class_name="bg-emerald-50 text-emerald-700 text-xs font-medium px-2 py-1 rounded-full",
                    ),
                ),
                class_name="flex flex-wrap gap-2 mt-3",
            ),
            class_name="p-4",
        ),
        rx.el.div(
            rx.el.button(
                rx.icon("heart", size=16, class_name="mr-2"),
                "Express Interest",
                class_name="w-full text-center font-semibold text-white bg-gradient-to-r from-emerald-500 to-teal-500 hover:from-emerald-600 hover:to-teal-600 py-2.5 px-4 rounded-lg transition-all shadow-md hover:shadow-lg flex items-center justify-center",
            ),
            class_name="p-4 border-t border-gray-100",
        ),
        class_name="bg-white rounded-xl shadow-md border border-gray-100 hover:shadow-xl hover:-translate-y-1 transition-all duration-300 flex flex-col justify-between",
    )