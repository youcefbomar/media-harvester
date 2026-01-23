import os
import shutil
import click

IMAGE_EXTENSIONS = tuple([".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".tiff"])


#gets all images in a dir and its subdirs
def get_images_paths(searh_location):
    images_paths = []
    for directories,_,files_paths in os.walk(searh_location):
        for file in files_paths :
            if file.endswith(IMAGE_EXTENSIONS):
                images_paths.append(directories+"/"+file)
                print(directories+"/"+file)
    return images_paths


#copies all images to a wanted location
def copy_images(images, destination):
    os.makedirs(destination, exist_ok=True)
    for image in images:
        shutil.copy2(image, destination)

@click.command()
@click.option("-s", "--source",help="Where you want to search for images")
@click.option("-d", "--destination",help="Where you want to copy your images")
def main(source, destination):
    images= get_images_paths(source)
    copy_images(images, destination) 

if __name__ == "__main__":
   main() 
