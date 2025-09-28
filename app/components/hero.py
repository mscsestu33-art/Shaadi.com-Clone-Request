import reflex as rx
from app.states.profile_state import ProfileState


def hero_section() -> rx.Component:
    """The main hero section with a search form."""
    return rx.el.section(
        rx.el.div(
            rx.el.h1(
                "Find your ",
                rx.el.span("Special Someone", class_name="text-emerald-500"),
                class_name="text-4xl md:text-6xl font-bold tracking-tighter text-gray-800",
            ),
            rx.el.p(
                "The #1 Matrimony Service for Indians worldwide.",
                class_name="mt-4 text-lg md:text-xl text-gray-600 max-w-2xl mx-auto",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.el.label(
                            "I'm looking for a",
                            class_name="text-sm font-medium text-gray-700",
                        ),
                        rx.el.select(
                            rx.el.option("Female", value="Female"),
                            rx.el.option("Male", value="Male"),
                            default_value=ProfileState.search_gender,
                            on_change=ProfileState.set_search_gender,
                            class_name="w-full mt-1 p-3 rounded-lg border-gray-200 focus:ring-emerald-500 focus:border-emerald-500",
                        ),
                        class_name="flex-1",
                    ),
                    rx.el.div(
                        rx.el.label(
                            "aged", class_name="text-sm font-medium text-gray-700"
                        ),
                        rx.el.div(
                            rx.el.select(
                                rx.foreach(
                                    range(18, 71), lambda x: rx.el.option(x.to_string())
                                ),
                                default_value=ProfileState.search_age_from,
                                on_change=ProfileState.set_search_age_from,
                                class_name="w-full mt-1 p-3 rounded-lg border-gray-200 focus:ring-emerald-500 focus:border-emerald-500",
                            ),
                            rx.el.span("to", class_name="mx-2 text-gray-500"),
                            rx.el.select(
                                rx.foreach(
                                    range(18, 71), lambda x: rx.el.option(x.to_string())
                                ),
                                default_value=ProfileState.search_age_to,
                                on_change=ProfileState.set_search_age_to,
                                class_name="w-full mt-1 p-3 rounded-lg border-gray-200 focus:ring-emerald-500 focus:border-emerald-500",
                            ),
                            class_name="flex items-center",
                        ),
                        class_name="flex-1",
                    ),
                    rx.el.div(
                        rx.el.label(
                            "of religion",
                            class_name="text-sm font-medium text-gray-700",
                        ),
                        rx.el.select(
                            rx.el.option("Hindu", value="Hindu"),
                            rx.el.option("Muslim", value="Muslim"),
                            rx.el.option("Sikh", value="Sikh"),
                            rx.el.option("Christian", value="Christian"),
                            rx.el.option("Other", value="Other"),
                            default_value=ProfileState.search_religion,
                            on_change=ProfileState.set_search_religion,
                            class_name="w-full mt-1 p-3 rounded-lg border-gray-200 focus:ring-emerald-500 focus:border-emerald-500",
                        ),
                        class_name="flex-1",
                    ),
                    rx.el.button(
                        "Let's Begin",
                        class_name="w-full md:w-auto h-full bg-gradient-to-r from-emerald-500 to-teal-500 text-white font-bold py-3 px-8 rounded-lg shadow-lg hover:shadow-xl transition-all self-end",
                    ),
                    class_name="mt-8 grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4 items-end",
                ),
                class_name="mt-8 p-6 md:p-8 bg-white/70 backdrop-blur-lg rounded-2xl shadow-lg border border-gray-100",
            ),
            class_name="container mx-auto px-4 text-center py-20 md:py-28",
        ),
        class_name="bg-emerald-50",
    )