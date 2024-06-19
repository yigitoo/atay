CREATE DATABASE IF NOT EXISTS `atay`;
USE `atay`;

CREATE TABLE IF NOT EXISTS `users` (
    `id` INTEGER NOT NULL AUTO_INCREMENT,
    `user_id` VARCHAR(255) NOT NULL,
    `name` TEXT NOT NULL,
    `email` VARCHAR(255) NOT NULL,
    `password` TEXT NOT NULL,
    `created_at` DATETIME DEFAULT CURRENT_TIMESTAMP NOT NULL,
    `updated_at` DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP NOT NULL,
    UNIQUE (`email`, `user_id`),
    PRIMARY KEY (`id`)
);

/*
-- INSERT INTO `users` ( `user_id`, `name`, `email`, `password` )
-- VALUES ( 'ADMIN', 'ADMIN', 'ADMIN@ATAY', 'scrypt:32768:8:1$YIRrJDcHFhbVAe0I$dfd57ab9ae62bf9783ef614594ce6e2fb7880e7564c6c9c33f2d03ac71a382284ed556818269b9b6ea9fd6f23c35677ac2185b496671913ac6c6cd7646e3ed38' );
*/

CREATE TABLE IF NOT EXISTS `structures` (
    `struct_id` INTEGER NOT NULL AUTO_INCREMENT,
    `added_by` TEXT NOT NULL,
    `struct_address` VARCHAR(255) NOT NULL,
    `is_collapsed` BOOLEAN NOT NULL,
    `risk` INTEGER NOT NULL,
    `when_risk_appeared` DATETIME NULL,
    `coordinates` TEXT NOT NULL,
    `x_length` REAL NOT NULL,
    `y_length` REAL NOT NULL,
    `z_length` REAL NOT NULL,
    `card_count` INTEGER NOT NULL,
    `created_at` DATETIME NOT NULL,
    UNIQUE (`struct_id`),
    PRIMARY KEY (`struct_id`)
);

CREATE TABLE IF NOT EXISTS `card_datasets` (
    `id` INTEGER NOT NULL AUTO_INCREMENT,
    `struct_id` INTEGER NOT NULL,
    `card_id` INTEGER NOT NULL,
    `accel_x` REAL NOT NULL,
    `accel_y` REAL NOT NULL,
    `accel_z` REAL NOT NULL,
    `gyro_x` REAL NOT NULL,
    `gyro_y` REAL NOT NULL,
    `gyro_z` REAL NOT NULL,
    `upload_time` DATETIME NOT NULL,
    PRIMARY KEY (`id`)
);

CREATE TABLE IF NOT EXISTS `cards` (
    `id` INTEGER NOT NULL AUTO_INCREMENT,
    `struct_id` INTEGER NOT NULL,
    `card_id` INTEGER NOT NULL,
    `x_coordinate` REAL NOT NULL,
    `y_coordinate` REAL NOT NULL,
    `z_coordinate` REAL NOT NULL,
    `is_active` BOOLEAN NOT NULL,
    `expires_in` DATETIME NOT NULL,
    PRIMARY KEY (`id`)
);
-- P.S: I use x/y/z_length for dimensions of structures.
-- And I also use x/y/z_coordinates for position of individual PCB cards in/on/... a structure.



CREATE TABLE IF NOT EXISTS `complaints` (
    `id` INTEGER NOT NULL AUTO_INCREMENT,
    `sender` INTEGER NOT NULL,
    `category` VARCHAR(255) NOT NULL,
    `message` TEXT NOT NULL,
    `when_compliment_sended` DATETIME NOT NULL,
);

