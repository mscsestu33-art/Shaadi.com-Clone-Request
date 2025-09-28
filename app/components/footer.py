import reflex as rx


def footer() -> rx.Component:
    """A comprehensive footer for the matrimonial site."""
    return rx.el.footer(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.icon("gem", size=24, class_name="text-emerald-500"),
                        rx.el.span(
                            "SoulMates", class_name="text-xl font-bold text-gray-800"
                        ),
                        class_name="flex items-center gap-2 mb-4",
                    ),
                    rx.el.p(
                        "Your journey to a happy marriage starts here. Find your soulmate with the world's most trusted matrimony service.",
                        class_name="text-gray-500 max-w-xs",
                    ),
                    rx.el.div(
                        rx.icon(
                            "facebook",
                            class_name="text-gray-400 hover:text-emerald-600 cursor-pointer",
                        ),
                        rx.icon(
                            "twitter",
                            class_name="text-gray-400 hover:text-emerald-600 cursor-pointer",
                        ),
                        rx.icon(
                            "instagram",
                            class_name="text-gray-400 hover:text-emerald-600 cursor-pointer",
                        ),
                        class_name="flex gap-4 mt-6",
                    ),
                    class_name="col-span-2",
                ),
                rx.el.div(
                    rx.el.h3(
                        "Quick Links", class_name="font-semibold text-gray-800 mb-4"
                    ),
                    rx.el.div(
                        rx.el.a(
                            "About Us",
                            href="#",
                            class_name="text-gray-500 hover:text-emerald-600",
                        ),
                        rx.el.a(
                            "Contact Us",
                            href="#",
                            class_name="text-gray-500 hover:text-emerald-600",
                        ),
                        rx.el.a(
                            "Success Stories",
                            href="#",
                            class_name="text-gray-500 hover:text-emerald-600",
                        ),
                        rx.el.a(
                            "Careers",
                            href="#",
                            class_name="text-gray-500 hover:text-emerald-600",
                        ),
                        class_name="flex flex-col gap-2",
                    ),
                ),
                rx.el.div(
                    rx.el.h3("Legal", class_name="font-semibold text-gray-800 mb-4"),
                    rx.el.div(
                        rx.el.a(
                            "Privacy Policy",
                            href="#",
                            class_name="text-gray-500 hover:text-emerald-600",
                        ),
                        rx.el.a(
                            "Terms of Use",
                            href="#",
                            class_name="text-gray-500 hover:text-emerald-600",
                        ),
                        rx.el.a(
                            "Be Safe Online",
                            href="#",
                            class_name="text-gray-500 hover:text-emerald-600",
                        ),
                        class_name="flex flex-col gap-2",
                    ),
                ),
                rx.el.div(
                    rx.el.h3(
                        "Need Help?", class_name="font-semibold text-gray-800 mb-4"
                    ),
                    rx.el.p("Member Login", class_name="text-gray-500"),
                    rx.el.p("Sign Up", class_name="text-gray-500"),
                    rx.el.p("Customer Support", class_name="text-gray-500"),
                ),
                class_name="container mx-auto grid grid-cols-2 md:grid-cols-5 gap-8 py-12 px-4",
            ),
            rx.el.div(
                rx.el.p(
                    "© 2024 SoulMates. All rights reserved.",
                    class_name="text-gray-500 text-sm",
                ),
                class_name="container mx-auto py-6 px-4 border-t border-gray-200 text-center",
            ),
        ),
        class_name="bg-gray-100",
    )