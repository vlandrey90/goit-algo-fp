import turtle


def get_recursion_level():
    while True:
        try:
            level = int(input("Введіть рівень рекурсії від 1 до 12: "))

            if 1 <= level <= 12:
                return level

            print("Помилка: рівень рекурсії має бути від 1 до 12.")

        except ValueError:
            print("Помилка: введіть ціле число.")


def draw_pythagoras_tree(t, branch_length, level):
    if level == 0:
        return

    t.forward(branch_length)

    t.left(45)
    draw_pythagoras_tree(t, branch_length * 0.7, level - 1)

    t.right(90)
    draw_pythagoras_tree(t, branch_length * 0.7, level - 1)

    t.left(45)
    t.backward(branch_length)


def main():
    level = get_recursion_level()

    screen = turtle.Screen()
    screen.title("Фрактал Дерево Піфагора")
    screen.bgcolor("white")

    t = turtle.Turtle()
    t.color("brown")
    t.speed(0)
    t.hideturtle()
    t.left(90)

    t.penup()
    t.goto(0, -250)
    t.pendown()

    draw_pythagoras_tree(t, 120, level)

    screen.mainloop()


if __name__ == "__main__":
    main()