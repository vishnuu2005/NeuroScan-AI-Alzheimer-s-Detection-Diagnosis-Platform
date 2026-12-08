import os
import random
import argparse
from PIL import Image
from torchvision import transforms


def augment_and_balance(data_dir, target_dir, image_size=128, seed=42):
    """
    Augment and balance classes by generating extra images for minority classes.

    Args:
        data_dir (str): Original dataset path (subfolders per class)
        target_dir (str): Folder to save augmented/balanced images
        image_size (int): Resize images to this size
        seed (int): Random seed for reproducible augmentation
    """
    if not data_dir or not os.path.isdir(data_dir):
        raise FileNotFoundError(f"Source dataset directory not found: '{data_dir}'")
    if image_size <= 0:
        raise ValueError("image_size must be a positive integer.")

    if seed is not None:
        random.seed(seed)

    os.makedirs(target_dir, exist_ok=True)
    classes = sorted([cls for cls in os.listdir(data_dir) if os.path.isdir(os.path.join(data_dir, cls))])
    if not classes:
        raise ValueError(f"No class subdirectories found in '{data_dir}'")

    # Count images per class
    class_counts = {
        cls: len([f for f in os.listdir(os.path.join(data_dir, cls)) if os.path.isfile(os.path.join(data_dir, cls, f))])
        for cls in classes
    }
    max_count = max(class_counts.values())
    if max_count == 0:
        raise ValueError(f"No image files found across classes in '{data_dir}'")
    print(f"Original class counts: {class_counts}, balancing to {max_count} per class.")

    # Define augmentation transforms
    augment_transforms = transforms.Compose([
        transforms.RandomHorizontalFlip(),
        transforms.RandomVerticalFlip(),
        transforms.RandomRotation(15),
        transforms.ColorJitter(brightness=0.2, contrast=0.2, saturation=0.2),
        transforms.Resize((image_size, image_size))
    ])

    for cls in classes:
        src_dir = os.path.join(data_dir, cls)
        dst_dir = os.path.join(target_dir, cls)
        os.makedirs(dst_dir, exist_ok=True)

        images = [f for f in os.listdir(src_dir) if os.path.isfile(os.path.join(src_dir, f))]
        count = len(images)

        # Copy original images safely
        for img_name in images:
            img_path = os.path.join(src_dir, img_name)
            with Image.open(img_path) as img:
                img.convert("RGB").save(os.path.join(dst_dir, img_name))

        # Generate augmented images until class reaches max_count
        while count < max_count:
            img_name = random.choice(images)
            img_path = os.path.join(src_dir, img_name)
            with Image.open(img_path) as raw_img:
                img_aug = augment_transforms(raw_img.convert("RGB"))

            # Slight random zoom/crop
            width, height = img_aug.size
            scale = random.uniform(0.9, 1.1)  # 90% - 110%
            new_width = int(width * scale)
            new_height = int(height * scale)
            img_aug = img_aug.resize((new_width, new_height), Image.BILINEAR)
            left = max(0, (new_width - width) // 2)
            top = max(0, (new_height - height) // 2)
            img_aug = img_aug.crop((left, top, left + width, top + height))

            # Save augmented image
            img_aug.save(os.path.join(dst_dir, f"aug_{count}.jpg"))
            count += 1

    print(f"Augmentation complete. Augmented dataset saved to: {target_dir}")
    return {cls: max_count for cls in classes}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Augment and balance Alzheimer MRI dataset classes.")
    parser.add_argument("--data-dir", default=os.getenv("DATA_DIR", "data/train"), help="Source train directory")
    parser.add_argument("--target-dir", default="data/train_aug", help="Output augmented directory")
    parser.add_argument("--image-size", type=int, default=128, help="Target square image size")
    parser.add_argument("--seed", type=int, default=42, help="Random seed")
    args = parser.parse_args()
    augment_and_balance(args.data_dir, args.target_dir, image_size=args.image_size, seed=args.seed)