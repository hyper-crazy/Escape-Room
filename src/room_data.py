ROOM = {
    "safe_codes": {
        "wall_safe": "915",
        "drawer_safe": "765"
    },

    "objects": {
        "desk": {
            "gives": "note_time",
            "text": "Note: My time has ended."
        },
        "clock": {
            "gives": "clock_time",
            "text": "The clock is stopped at 09:15."
        },
        "bookshelf": {
            "gives": "note_series",
            "text": (
                "You see several book series:\n"
                "- Harry Potter\n"
                "- Lord of the Rings\n"
                "- A Song of Ice and Fire"
            )
        },
        "painting": {
            "reveals": "wall_safe"
        },
        "wall_safe": {
            "requires_knowledge": "code_wall",
            "gives": "key_power"
        },
        "control_box": {
            "requires_item": "key_power",
            "gives": "power_on"
        },
        "drawer": {
            "reveals": "drawer_safe"
        },
        "drawer_safe": {
            "requires_knowledge": "code_drawer",
            "gives": "key_exit"
        },
        "door": {
            "requires_item": "key_exit",
            "requires_power": True
        }
    },

    "deductions": [
        {
            "requires": {"note_time", "clock_time"},
            "produces": "code_wall",
            "reason": "The note refers to time, and the clock shows when it stopped."
        },
        {
            "requires": {"note_series"},
            "produces": "code_drawer",
            "reason": (
                "The bookshelf shows three series with 7, 6, and 5 books respectively.\n"
                "Putting them in order gives the code 765."
            )
        }
    ]
}
