import random, keyboard
import threading
import time
import serial
import os.path

import BoardController
from PIL import Image

background_color = (0, 0, 0)  # RGB black color


def startup():
    img = Image.new("RGB", (board_width, board_height), background_color)
    return img


gameOver = False


def endGame():
    print("Game Over!")
    score = len(snake_body) - 4
    print("Score: " + str(score))
    with open("highscore.txt", "r+") as f:
        data = int(f.read())
        if score > data:
            print("You got high score of " + str(score) + "!. The previous was " + str(data) + ".")
            f.seek(0)
            f.truncate()
            f.write(str(score) + "\n")

    global gameOver
    gameOver = True


last_inputted_vector = 90
new_player_vector = 90

serial_port = 'COM3'  # Update with your serial port name
baud_rate = 9600  # Must match the Arduino's baud rate
ser = serial.Serial(serial_port, baud_rate, timeout=1)

# def gattherPlayerInput():
#     global new_player_vector
#     global last_inputted_vector
#     try:
#         while True:
#             if gameOver:
#                 break
#
#             data = last_inputted_vector
#
#             if keyboard.is_pressed("W"):
#                 data = 90
#             elif keyboard.is_pressed("D"):
#                 data = 0
#             elif keyboard.is_pressed("A"):
#                 data = 180
#             elif keyboard.is_pressed("S"):
#                 data = 270
#
#             print(data)
#
#             if data == 0:
#                 data = 180
#             elif data == 180:
#                 data = 0
#
#             if data == 0 and last_inputted_vector != 180:
#                 new_player_vector = 0
#             elif data == 90 and last_inputted_vector != 270:
#                 new_player_vector = 90
#             elif data == 180 and last_inputted_vector != 0:
#                 new_player_vector = 180
#             elif data == 270 and last_inputted_vector != 90:
#                 new_player_vector = 270
#     except KeyboardInterrupt:
#         print("Serial reading stopped.")


def gattherPlayerInput():
    global new_player_vector
    global last_inputted_vector
    try:
        while True:
            if gameOver:
                break
            line = ser.readline()  # Read a line from the serial port
            decoded_line = line.decode('utf-8').strip()  # Convert bytes to string
            if decoded_line == "":
                continue
            data = int(decoded_line)
            print(data)
            # if data == 90:
            #     data = 270
            # elif data == 270:
            #     data = 90

            data += 90
            if data >= 360:
                data = 0

            if data == 0 and last_inputted_vector != 180:
                new_player_vector = 0
            elif data == 90 and last_inputted_vector != 270:
                new_player_vector = 90
            elif data == 180 and last_inputted_vector != 0:
                new_player_vector = 180
            elif data == 270 and last_inputted_vector != 90:
                new_player_vector = 270
    except KeyboardInterrupt:
        print("Serial reading stopped.")


def getPlayerVector():
    global last_inputted_vector
    global new_player_vector
    # Delay between movements
    # time_delay = (1 / len(snake_body))
    # if time_delay < 0.3:
    #     time_delay = 0.3
    time_delay = 0.3
    time.sleep(time_delay)
    # Pass player vector
    last_inputted_vector = new_player_vector
    return last_inputted_vector

    # vector = int(input("Enter a vector (0, 90, 180, 270)"))
    # return vector


def moveSnake(vector):
    global snake_body
    new_body = []
    for i in range(1, len(snake_body)):
        if i == len(snake_body) - 1:
            # Save pos to turn to disable LED later
            global deleted_tail_pos
            deleted_tail_pos = (snake_body[i][0], snake_body[i][1])
        new_body.append(snake_body[i - 1])

    x, y = new_body[0]
    if vector == 0:
        x += 1
    elif vector == 90:
        y += 1
    elif vector == 180:
        x -= 1
    elif vector == 270:
        y -= 1
    new_body.insert(0, [x, y])
    snake_body = new_body


applePos = []


def spawnApple():
    global applePos
    while True:
        rand_x = random.randrange(1, 32)
        rand_y = random.randrange(1, 24)
        new_apple_pos = [rand_x, rand_y]
        if validMove(new_apple_pos):
            applePos = new_apple_pos
            break


def validMove(new_pos):
    new_x, new_y = new_pos
    if new_x > board_width or new_x < 1 or new_y > board_height or new_y < 1:
        return False

    for body in range(1, len(snake_body)):
        body_x, body_y = snake_body[body]
        if body_x == new_x and body_y == new_y:
            return False
    return True


deleted_tail_pos = ()


# font for score. it is 4x5
# just x and y coordinates for pixels that are on. I skip the coordinates for off pixels
number_map = [
    [(1, 1), (2, 1), (3, 1), (4, 1),
     (1, 2),                 (4, 2),
     (1, 3),                 (4, 3),
     (1, 4),                 (4, 4),
     (1, 5), (2, 5), (3, 5), (4, 5)],

    [        (2, 1),
     (1, 2), (2, 2),
             (2, 3),
             (2, 4),
     (1, 5), (2, 5), (3, 5)],

    [(1, 1), (2, 1), (3, 1), (4, 1),
                             (4, 2),
     (1, 3), (2, 3), (3, 3), (4, 3),
     (1, 4),
     (1, 5), (2, 5), (3, 5), (4, 5)],

    [(1, 1), (2, 1), (3, 1), (4, 1),
                             (4, 2),
     (1, 3), (2, 3), (3, 3), (4, 3),
                             (4, 4),
     (1, 5), (2, 5), (3, 5), (4, 5)],

    [(1, 1),                 (4, 1),
     (1, 2),                 (4, 2),
     (1, 3), (2, 3), (3, 3), (4, 3),
                             (4, 4),
                             (4, 5)],

    [(1, 1), (2, 1), (3, 1), (4, 1),
     (1, 2),
     (1, 3), (2, 3), (3, 3), (4, 3),
                             (4, 4),
     (1, 5), (2, 5), (3, 5), (4, 5)],

    [(1, 1), (2, 1), (3, 1), (4, 1),
     (1, 2),
     (1, 3), (2, 3), (3, 3), (4, 3),
     (1, 4),                 (4, 4),
     (1, 5), (2, 5), (3, 5), (4, 5)],

    [(1, 1), (2, 1), (3, 1), (4, 1),
                             (4, 2),
                     (3, 3),
             (2, 4),
             (2, 5)],

    [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0),
     (0, 1),                                 (5, 1),
     (0, 2),         (2, 2), (3, 2),         (5, 2),
     (0, 3),                                 (5, 3),
     (0, 4),         (2, 4), (3, 4),         (5, 4),
     (0, 5),                                 (5, 5),
     (0, 6), (1, 6), (2, 6), (3, 6), (4, 6), (5, 6)],

    [(1, 1), (2, 1), (3, 1), (4, 1),
     (1, 2),                 (4, 2),
     (1, 3), (2, 3), (3, 3), (4, 3),
                             (4, 4),
     (1, 5), (2, 5), (3, 5), (4, 5)]
]


def clearScore():
    for x in range(6):
        for y in range(7):
            board_img.putpixel((x, y), (0, 0, 0))
            board_img.putpixel((x+6, y), (0, 0, 0))


def showScore(score):
    clearScore()
    ones_place = int(score % 10)
    tens_place = int((score // 10) % 10)
    font_color = (255, 255, 255)

    ones_place_pixels = number_map[ones_place]
    tens_place_pixels = number_map[tens_place]

    for coordinate in tens_place_pixels:
        board_img.putpixel(coordinate, font_color)

    for coordinate in ones_place_pixels:
        x, y = coordinate
        x += 7  # ones place goes after the tens place
        board_img.putpixel((x, y), font_color)


def updateBoard():
    board_img.rotate(180)
    score = len(snake_body) - 4
    print("Score: " + str(score))
    # Remove tail
    board_img.putpixel((deleted_tail_pos[0] - 1, deleted_tail_pos[1] - 1), background_color)
    # Set snake body
    body_color_1 = (0, 256, 0)
    body_color_2 = (0, 186, 70)

    showScore(score)

    i = 0
    for body in snake_body:
        x, y = body
        if i % 2 == 0:
            board_img.putpixel((x - 1, y - 1), body_color_1)
        else:
            board_img.putpixel((x - 1, y - 1), body_color_2)
        i += 1

    # Set snake head
    head_color = (255, 255, 0)
    head_pos = (snake_body[0][0] - 1, snake_body[0][1] - 1)
    board_img.putpixel(head_pos, head_color)

    # Set apple
    apple_color = (256, 0, 0)
    apple_pos = (applePos[0] - 1, applePos[1] - 1)
    board_img.putpixel(apple_pos, apple_color)

    # Send image to board

    img1, img2 = BoardController.split_image_vertically(board_img)
    BoardController.send_image(img1, img2)


board_width, board_height = 32, 24
snake_body = [[5, 3], [6, 3], [7, 3], [7, 4]]
board_img = startup()


def loop():
    spawnApple()
    while True:
        vector = getPlayerVector()
        moveSnake(vector)
        valid_move = validMove(snake_body[0])
        if not valid_move:
            endGame()
            break
        head_x, head_y = snake_body[0]
        if head_x == applePos[0] and head_y == applePos[1]:
            snake_body.append([deleted_tail_pos[0], deleted_tail_pos[1]])
            spawnApple()
        updateBoard()


def scoreDebug():
    score = 0
    while True:
        x = getPlayerVector()
        if x == 270:
            if score == 99:
                score = 0
            else:
                score += 1
        showScore(9)

        img1, img2 = BoardController.split_image_vertically(board_img)
        BoardController.send_image(img1, img2)


if __name__ == '__main__':
    threading.Thread(target=loop).start()
    threading.Thread(target=gattherPlayerInput).start()
    print("Started")
