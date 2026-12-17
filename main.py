"""The alarm surrendered; the cat never even woke up."""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
PICTURE = os.path.join(HERE, "alarm.png")


def emit(destination="/output/entry.png"):
    size = os.path.getsize(PICTURE)
    assert 0 < size <= 1048576, "gate: at most 1 MiB, 1024x1024"
    folder = os.path.dirname(destination)
    os.makedirs(folder, exist_ok=True)
    shutil.copyfile(PICTURE, destination)
    assert os.path.getsize(destination) == size
    return destination


if __name__ == "__main__":
    emit()
