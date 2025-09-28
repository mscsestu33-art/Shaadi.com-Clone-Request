import reflex as rx


def navbar() -> rx.Component:
    """A stylish navigation bar for the matrimonial site."""
    return rx.el.header(
        rx.el.div(
            rx.el.div(
                rx.icon("gem", size=28, class_name="text-emerald-500"),
                rx.el.span(
                    "SoulMates",
                    class_name="text-2xl font-bold text-gray-800 tracking-tighter",
                ),
                class_name="flex items-center gap-2",
            ),
            rx.el.nav(
                rx.el.a(
                    "Search",
                    href="#",
                    class_name="text-gray-600 hover:text-emerald-600 font-medium transition-colors",
                ),
                rx.el.a(
                    "Matches",
                    href="#",
                    class_name="text-gray-600 hover:text-emerald-600 font-medium transition-colors",
                ),
                rx.el.a(
                    "Success Stories",
                    href="#testimonials",
                    class_name="text-gray-600 hover:text-emerald-600 font-medium transition-colors",
                ),
                rx.el.a(
                    "Membership",
                    href="#",
                    class_name="text-gray-600 hover:text-emerald-600 font-medium transition-colors",
                ),
                class_name="hidden md:flex items-center gap-8",
            ),
            rx.el.div(
                rx.el.button(
                    "Log In",
                    class_name="font-medium text-gray-600 hover:text-gray-900 transition-colors px-4 py-2",
                ),
                rx.el.button(
                    "Sign Up",
                    class_name="font-medium text-white bg-emerald-500 hover:bg-emerald-600 px-4 py-2 rounded-lg shadow-sm transition-all",
                ),
                class_name="flex items-center gap-2",
            ),
            class_name="container mx-auto flex items-center justify-between p-4",
        ),
        class_name="w-full bg-white/80 backdrop-blur-md sticky top-0 z-50 border-b border-gray-100",
    )