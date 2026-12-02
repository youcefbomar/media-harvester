import os
import shutil
import click

IMAGE_EXTENSIONS = (
    ".jpg",
    ".jpeg",
    ".png",
    ".gif",
    ".bmp",
    ".webp",
    ".tiff",
)

VIDEO_EXTENTIONS = (
    ".mp4",
    ".mkv",
    ".wmv",
    ".webm",
)


# Gets all images and videos in a directory and its subdirectories
def get_media_paths(search_location, type):
    if type == "0":
        extentions = IMAGE_EXTENSIONS + VIDEO_EXTENTIONS
    elif type == "1":
        extentions = IMAGE_EXTENSIONS
    elif type == "2":
        extentions = VIDEO_EXTENTIONS
    else:
        return None
    images_paths = []

    for directory, _, files in os.walk(search_location):
        for file in files:
            if file.lower().endswith(extentions):
                image_path = os.path.join(directory, file)
                images_paths.append(image_path)
                print(image_path)

    return images_paths


# Copies images and skips files that already exist
def copy_media(medias, destination):
    os.makedirs(destination, exist_ok=True)

    copied = 0
    skipped = 0
    failed = 0

    for media in medias:
        destination_path = os.path.join(destination, os.path.basename(media))

        # Check if a file with the same name exists
        if os.path.exists(destination_path):
            print(f"SKIPPED: {media}")
            skipped += 1
            continue

        try:
            shutil.copy2(media, destination_path)
            print(f"COPIED: {media}")
            copied += 1

        except (OSError, shutil.Error) as error:
            print(f"FAILED: {media} - {error}")
            failed += 1

    print("\n--- Summary ---")
    print(f"Copied:  {copied}")
    print(f"Skipped: {skipped}")
    print(f"Failed:  {failed}")


@click.command()
@click.option(
    "-s", "--source", required=True, help="Where you want to search for medias"
)
@click.option(
    "-d", "--destination", required=True, help="Where you want to copy your medias"
)
@click.option(
    "-t",
    "--type",
    required=True,
    help="Do you want images or videos or both : 0.All , 1.Images , 3.Videos",
)
def main(source, destination, type):
    medias = get_media_paths(source, type)
    copy_media(medias, destination)


if __name__ == "__main__":
    main()
