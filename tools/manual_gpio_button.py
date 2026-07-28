from core.input.actions import InputAction
from core.input.gpio_input import GPIOInput

GPIO_PIN = 5


def main():
    gpio = GPIOInput(
        pin=GPIO_PIN,
        action=InputAction.NEXT_PAGE,
    )

    print(f"GPIO {GPIO_PIN} button test")
    print("Press the button. Ctrl+C exits.")

    try:
        while True:
            action = gpio.read_action()
            print(action.name)
    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        gpio.close()


if __name__ == "__main__":
    main()