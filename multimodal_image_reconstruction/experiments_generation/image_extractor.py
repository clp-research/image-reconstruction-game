from pathlib import Path
import shutil


def extract_images(in_dir, out_dir):
    in_dir = Path(in_dir)
    out_dir = Path(out_dir)

    experiments = [p for p in in_dir.iterdir() if p.is_dir()]

    for exp_path in experiments:
        exp_name = exp_path.name
        save_path = out_dir / exp_name
        save_path.mkdir(parents=True, exist_ok=True)
        levels = [p for p in exp_path.iterdir() if p.is_dir()]
        for level in levels:
            level_path = save_path / level.name

            level_path.mkdir(parents=True, exist_ok=True)
            instances = [p for p in level.iterdir() if p.is_dir()]
            i = 0
            for instance in instances:
                image = [
                    p
                    for p in instance.iterdir()
                    if p.is_file()
                    and p.suffix.lower() in {".jpg", ".jpeg", ".png", ".bmp", ".gif"}
                ][0]
                image_path = level_path / f"{i}.jpeg"
                shutil.copy2(image, image_path)
                i += 1


if __name__ == "__main__":
    in_dir = "forza_2"
    out_dir = "resresres"
    extract_images(in_dir, out_dir)
