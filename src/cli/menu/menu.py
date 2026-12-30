from typing import Callable, Dict, Optional
import questionary


class Menu:
    def __init__(
        self,
        title: str,
        options: Dict[str, Callable[[], object]],
        exit_label: str = 'Exit',
        exit_after_action: bool = False
    ):
        self.title = title
        self.options = options
        self.exit_label = exit_label
        self.exit_after_action = exit_after_action

    def run(self) -> object:
        choices = list(self.options.keys()) + [self.exit_label]

        while True:
            print()
            selected: Optional[str] = questionary.select(self.title, choices=choices, use_arrow_keys=True, use_shortcuts=True).ask()

            if selected is None or selected == self.exit_label:
                break

            action = self.options.get(selected)
            if action:
                result = action()
                if self.exit_after_action and result:
                    return result

        return None

    