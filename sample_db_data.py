def insert_product(conn, type_, brand, model, price, image_url=""): #ADD IMAGES LATER? ===============================================================
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO products (type, brand, model, price, image_url) VALUES (?, ?, ?, ?, ?)",
        (type_, brand, model, price, image_url),
    )
    return cur.lastrowid

def load_data(conn):
    cur = conn.cursor()

    cpus = [
        # brand, model, price, socket, cores, threads, base, boost, tdp, igpu
        ("AMD", "Ryzen 5 5600", 149.0, "AM4", 6, 12, 3.5, 4.4, 65, 0),
        ("AMD", "Ryzen 5 5600X", 179.0, "AM4", 6, 12, 3.7, 4.6, 65, 0),
        ("AMD", "Ryzen 7 5800X", 249.0, "AM4", 8, 16, 3.8, 4.7, 105, 0),
        ("AMD", "Ryzen 9 5900X", 359.0, "AM4", 12, 24, 3.7, 4.8, 105, 0),
        ("AMD", "Ryzen 7 5700G", 219.0, "AM4", 8, 16, 3.8, 4.6, 65, 1),
        ("AMD", "Ryzen 5 7600", 229.0, "AM5", 6, 12, 3.8, 5.1, 65, 1),
        ("AMD", "Ryzen 5 7600X", 259.0, "AM5", 6, 12, 4.7, 5.3, 105, 0),
        ("AMD", "Ryzen 7 7700", 329.0, "AM5", 8, 16, 3.8, 5.3, 65, 1),
        ("AMD", "Ryzen 7 7700X", 349.0, "AM5", 8, 16, 4.5, 5.4, 105, 0),
        ("AMD", "Ryzen 9 7900", 429.0, "AM5", 12, 24, 3.7, 5.4, 65, 1),
        ("Intel", "Core i5-12400F", 159.0, "LGA1700", 6, 12, 2.5, 4.4, 65, 0),
        ("Intel", "Core i5-13400F", 199.0, "LGA1700", 10, 16, 2.5, 4.6, 65, 0),
        ("Intel", "Core i5-13600K", 319.0, "LGA1700", 14, 20, 3.5, 5.1, 125, 0),
        ("Intel", "Core i5-14600K", 339.0, "LGA1700", 14, 20, 3.5, 5.3, 125, 0),
        ("Intel", "Core i7-12700F", 279.0, "LGA1700", 12, 20, 2.1, 4.9, 65, 0),
        ("Intel", "Core i7-13700K", 409.0, "LGA1700", 16, 24, 3.4, 5.4, 125, 0),
        ("Intel", "Core i7-14700K", 449.0, "LGA1700", 20, 28, 3.4, 5.6, 125, 0),
        ("Intel", "Core i9-12900K", 499.0, "LGA1700", 16, 24, 3.2, 5.2, 125, 0),
        ("Intel", "Core i9-13900K", 579.0, "LGA1700", 24, 32, 3.0, 5.8, 125, 0),
        ("Intel", "Core i9-14900K", 599.0, "LGA1700", 24, 32, 3.2, 6.0, 125, 0),
        ("AMD", "Ryzen 5 3600", 129.0, "AM4", 6, 12, 3.6, 4.2, 65, 0),
        ("AMD", "Ryzen 5 3600X", 149.0, "AM4", 6, 12, 3.8, 4.4, 95, 0),
        ("AMD", "Ryzen 7 3700X", 199.0, "AM4", 8, 16, 3.6, 4.4, 65, 0),
        ("AMD", "Ryzen 9 3900X", 299.0, "AM4", 12, 24, 3.8, 4.6, 105, 0),
        ("AMD", "Ryzen 9 5950X", 449.0, "AM4", 16, 32, 3.4, 4.9, 105, 0),
        ("AMD", "Ryzen 5 5600G", 179.0, "AM4", 6, 12, 3.9, 4.4, 65, 1),
        ("AMD", "Ryzen 7 5800X3D", 329.0, "AM4", 8, 16, 3.4, 4.5, 105, 0),
        ("AMD", "Ryzen 9 7900X", 469.0, "AM5", 12, 24, 4.7, 5.6, 170, 0),
        ("AMD", "Ryzen 9 7950X", 599.0, "AM5", 16, 32, 4.5, 5.7, 170, 0),
        ("AMD", "Ryzen 7 7800X3D", 399.0, "AM5", 8, 16, 4.2, 5.0, 120, 0),
        ("Intel", "Core i3-12100F", 99.0, "LGA1700", 4, 8, 3.3, 4.3, 60, 0),
        ("Intel", "Core i3-13100F", 119.0, "LGA1700", 4, 8, 3.4, 4.5, 60, 0),
        ("Intel", "Core i5-12400", 179.0, "LGA1700", 6, 12, 2.5, 4.4, 65, 1),
        ("Intel", "Core i7-12700K", 329.0, "LGA1700", 12, 20, 3.6, 5.0, 125, 0),
        ("Intel", "Core i7-13700KF", 399.0, "LGA1700", 16, 24, 3.4, 5.4, 125, 0),
        ("Intel", "Core i9-12900KF", 459.0, "LGA1700", 16, 24, 3.2, 5.2, 125, 0),
        ("Intel", "Core i9-13900KF", 559.0, "LGA1700", 24, 32, 3.0, 5.8, 125, 0),
        ("Intel", "Core i5-14600KF", 319.0, "LGA1700", 14, 20, 3.5, 5.3, 125, 0),
        ("Intel", "Core i7-14700KF", 429.0, "LGA1700", 20, 28, 3.4, 5.6, 125, 0),
        ("Intel", "Core i5-12600K", 259.0, "LGA1700", 10, 16, 3.7, 4.9, 125, 0),
    ]

    for b, m, p, socket, cores, threads, base, boost, tdp, igpu in cpus:
        pid = insert_product(conn, "CPU", b, m, p)
        cur.execute(
            
            "INSERT INTO cpu (product_id, socket, cores, threads, base_clock, boost_clock, tdp, integrated_gpu) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            (pid, socket, cores, threads, base, boost, tdp, igpu),
        )

    gpus = [
        # brand, model, price, chipset, vram, length_mm, tdp, rec_psu, slots
        ("NVIDIA", "GeForce RTX 4060", 299.0, "Ada", 8, 242, 115, 550, 2),
        ("NVIDIA", "GeForce RTX 4060 Ti 8GB", 399.0, "Ada", 8, 244, 160, 550, 2),
        ("NVIDIA", "GeForce RTX 4060 Ti 16GB", 449.0, "Ada", 16, 244, 165, 550, 2),
        ("NVIDIA", "GeForce RTX 4070", 599.0, "Ada", 12, 242, 200, 650, 2.5),
        ("NVIDIA", "GeForce RTX 4070 Super", 649.0, "Ada", 12, 267, 220, 650, 2.5),
        ("NVIDIA", "GeForce RTX 4070 Ti Super", 799.0, "Ada", 16, 285, 285, 750, 3),
        ("NVIDIA", "GeForce RTX 4080 Super", 999.0, "Ada", 16, 304, 320, 850, 3),
        ("NVIDIA", "GeForce RTX 4090", 1599.0, "Ada", 24, 336, 450, 1000, 3),
        ("AMD", "Radeon RX 7600", 269.0, "RDNA3", 8, 267, 165, 550, 2),
        ("AMD", "Radeon RX 7600 XT", 329.0, "RDNA3", 16, 281, 190, 600, 2.5),
        ("AMD", "Radeon RX 7700 XT", 449.0, "RDNA3", 12, 280, 245, 700, 2.5),
        ("AMD", "Radeon RX 7800 XT", 499.0, "RDNA3", 16, 279, 263, 700, 2.5),
        ("AMD", "Radeon RX 7900 GRE", 649.0, "RDNA3", 16, 281, 260, 800, 2.5),
        ("AMD", "Radeon RX 7900 XT", 799.0, "RDNA3", 20, 276, 315, 800, 2.5),
        ("AMD", "Radeon RX 7900 XTX", 999.0, "RDNA3", 24, 287, 355, 850, 3),
        ("Intel", "Arc A580", 189.0, "Alchemist", 8, 267, 185, 550, 2),
        ("Intel", "Arc A750", 249.0, "Alchemist", 8, 280, 225, 650, 2.5),
        ("Intel", "Arc A770 8GB", 299.0, "Alchemist", 8, 280, 225, 650, 2.5),
        ("Intel", "Arc A770 16GB", 329.0, "Alchemist", 16, 280, 225, 650, 2.5),
        ("NVIDIA", "GeForce RTX 3050 8GB", 229.0, "Ampere", 8, 242, 130, 550, 2),
        ("NVIDIA", "GeForce RTX 3060 12GB", 329.0, "Ampere", 12, 242, 170, 550, 2),
        ("NVIDIA", "GeForce RTX 3060 Ti", 399.0, "Ampere", 8, 242, 200, 600, 2),
        ("NVIDIA", "GeForce RTX 3070", 499.0, "Ampere", 8, 285, 220, 650, 2),
        ("NVIDIA", "GeForce RTX 3070 Ti", 579.0, "Ampere", 8, 290, 290, 750, 2.5),
        ("NVIDIA", "GeForce RTX 3080 10GB", 699.0, "Ampere", 10, 285, 320, 750, 2.5),
        ("NVIDIA", "GeForce RTX 3080 12GB", 799.0, "Ampere", 12, 300, 350, 850, 3),
        ("NVIDIA", "GeForce RTX 3090", 1299.0, "Ampere", 24, 336, 350, 850, 3),
        ("NVIDIA", "GeForce RTX 4070 Ti", 799.0, "Ada", 12, 285, 285, 750, 3),
        ("NVIDIA", "GeForce RTX 4080", 1199.0, "Ada", 16, 304, 320, 850, 3),
        ("AMD", "Radeon RX 6600", 229.0, "RDNA2", 8, 242, 132, 500, 2),
        ("AMD", "Radeon RX 6600 XT", 269.0, "RDNA2", 8, 242, 160, 550, 2),
        ("AMD", "Radeon RX 6650 XT", 299.0, "RDNA2", 8, 250, 180, 600, 2),
        ("AMD", "Radeon RX 6700 XT", 379.0, "RDNA2", 12, 280, 230, 650, 2.5),
        ("AMD", "Radeon RX 6800", 499.0, "RDNA2", 16, 267, 250, 650, 2.5),
        ("AMD", "Radeon RX 6800 XT", 579.0, "RDNA2", 16, 267, 300, 700, 2.5),
        ("AMD", "Radeon RX 6950 XT", 749.0, "RDNA2", 16, 287, 335, 850, 3),
        ("Intel", "Arc A380", 139.0, "Alchemist", 6, 222, 75, 450, 2),
        ("Intel", "Arc A310", 109.0, "Alchemist", 4, 170, 75, 300, 1.5),
        ("AMD", "Radeon RX 6500 XT", 169.0, "RDNA2", 4, 182, 107, 400, 2),
    ]

    for b, m, price, chipset, vram, length, tdp, rec_psu, slots in gpus:
        pid = insert_product(conn, "GPU", b, m, price)
        cur.execute(
            "INSERT INTO gpu (product_id, chipset, vram, length_mm, tdp, recommended_psu, slots_required) VALUES (?, ?, ?, ?, ?, ?, ?)", 
            (pid, chipset, vram, length, tdp, rec_psu, slots),
        )

    motherboards = [
        # brand, model, price, socket, form, chipset, ram_type, ram_slots, max_ram, pcie_ver, pcie_slots, m2_slots, sata
        ("ASUS", "ROG Strix B550-F Gaming", 169.0, "AM4", "ATX", "B550", "DDR4", 4, 128, "4.0", 2, 2, 6),
        ("MSI", "MAG B550 Tomahawk", 159.0, "AM4", "ATX", "B550", "DDR4", 4, 128, "4.0", 2, 2, 6),
        ("Gigabyte", "B550 Aorus Elite V2", 149.0, "AM4", "ATX", "B550", "DDR4", 4, 128, "4.0", 2, 2, 6),
        ("ASRock", "B550M Steel Legend", 139.0, "AM4", "mATX", "B550", "DDR4", 4, 128, "4.0", 2, 2, 6),
        ("ASUS", "TUF Gaming X570-Plus", 199.0, "AM4", "ATX", "X570", "DDR4", 4, 128, "4.0", 3, 2, 8),
        ("ASUS", "ROG Strix B650-A Gaming WiFi", 239.0, "AM5", "ATX", "B650", "DDR5", 4, 192, "5.0", 3, 3, 4),
        ("MSI", "PRO B650-P WiFi", 199.0, "AM5", "ATX", "B650", "DDR5", 4, 192, "5.0", 3, 3, 4),
        ("Gigabyte", "B650 Aorus Elite AX", 219.0, "AM5", "ATX", "B650", "DDR5", 4, 192, "5.0", 3, 3, 4),
        ("ASUS", "TUF Gaming X670E-Plus WiFi", 299.0, "AM5", "ATX", "X670E", "DDR5", 4, 192, "5.0", 3, 4, 4),
        ("MSI", "MAG Z690 Tomahawk WiFi DDR4", 249.0, "LGA1700", "ATX", "Z690", "DDR4", 4, 128, "5.0", 3, 4, 6),
        ("ASUS", "TUF Gaming Z690-Plus WiFi D4", 259.0, "LGA1700", "ATX", "Z690", "DDR4", 4, 128, "5.0", 3, 4, 6),
        ("Gigabyte", "Z690 Aorus Elite AX DDR4", 239.0, "LGA1700", "ATX", "Z690", "DDR4", 4, 128, "5.0", 3, 4, 6),
        ("MSI", "PRO Z790-A WiFi", 279.0, "LGA1700", "ATX", "Z790", "DDR5", 4, 192, "5.0", 3, 4, 6),
        ("ASUS", "ROG Strix Z790-A Gaming WiFi", 369.0, "LGA1700", "ATX", "Z790", "DDR5", 4, 192, "5.0", 3, 4, 6),
        ("Gigabyte", "Z790 Aorus Elite AX", 329.0, "LGA1700", "ATX", "Z790", "DDR5", 4, 192, "5.0", 3, 4, 6),
        ("ASRock", "H610M-HDV/M.2", 79.0, "LGA1700", "mATX", "H610", "DDR4", 2, 64, "4.0", 1, 1, 4),
        ("ASUS", "Prime B660M-A D4", 129.0, "LGA1700", "mATX", "B660", "DDR4", 4, 128, "4.0", 2, 2, 4),
        ("MSI", "B760M Mortar WiFi", 179.0, "LGA1700", "mATX", "B760", "DDR5", 4, 192, "5.0", 2, 2, 4),
        ("Gigabyte", "B760M Aorus Elite AX", 169.0, "LGA1700", "mATX", "B760", "DDR5", 4, 192, "5.0", 2, 2, 4),
        ("ASRock", "B760 Pro RS", 159.0, "LGA1700", "ATX", "B760", "DDR5", 4, 192, "5.0", 2, 3, 4),
        ("ASUS", "ROG Crosshair X670E Hero", 499.0, "AM5", "ATX", "X670E", "DDR5", 4, 192, "5.0", 3, 4, 6),
        ("ASUS", "ROG Maximus Z790 Hero", 599.0, "LGA1700", "ATX", "Z790", "DDR5", 4, 192, "5.0", 3, 5, 6),
        ("MSI", "MEG Z790 ACE", 699.0, "LGA1700", "E-ATX", "Z790", "DDR5", 4, 192, "5.0", 4, 5, 6),
        ("Gigabyte", "Z790 Aorus Xtreme", 799.0, "LGA1700", "E-ATX", "Z790", "DDR5", 4, 192, "5.0", 4, 5, 6),
        ("ASUS", "ROG Strix X670E-I Gaming WiFi", 379.0, "AM5", "ITX", "X670E", "DDR5", 2, 96, "5.0", 1, 2, 4),
        ("ASUS", "ROG Strix B650E-I Gaming WiFi", 299.0, "AM5", "ITX", "B650E", "DDR5", 2, 96, "5.0", 1, 2, 4),
        ("MSI", "MPG B650I Edge WiFi", 259.0, "AM5", "ITX", "B650", "DDR5", 2, 96, "5.0", 1, 2, 4),
        ("Gigabyte", "B650I Aorus Ultra", 269.0, "AM5", "ITX", "B650", "DDR5", 2, 96, "5.0", 1, 2, 4),
        ("ASUS", "ROG Strix Z690-I Gaming WiFi", 349.0, "LGA1700", "ITX", "Z690", "DDR5", 2, 96, "5.0", 1, 2, 4),
        ("MSI", "MEG Z690I Unify", 329.0, "LGA1700", "ITX", "Z690", "DDR5", 2, 96, "5.0", 1, 2, 4),
        ("ASRock", "B550 Phantom Gaming-ITX/AX", 199.0, "AM4", "ITX", "B550", "DDR4", 2, 64, "4.0", 1, 2, 4),
        ("Gigabyte", "B550I Aorus Pro AX", 199.0, "AM4", "ITX", "B550", "DDR4", 2, 64, "4.0", 1, 2, 4),
        ("MSI", "MPG B550I Gaming Edge WiFi", 189.0, "AM4", "ITX", "B550", "DDR4", 2, 64, "4.0", 1, 2, 4),
        ("ASRock", "X570 Phantom Gaming-ITX/TB3", 249.0, "AM4", "ITX", "X570", "DDR4", 2, 64, "4.0", 1, 2, 4),
        ("ASUS", "TUF Gaming B650M-Plus WiFi", 189.0, "AM5", "mATX", "B650", "DDR5", 4, 192, "5.0", 2, 2, 4),
        ("Gigabyte", "B650M Aorus Elite AX", 199.0, "AM5", "mATX", "B650", "DDR5", 4, 192, "5.0", 2, 2, 4),
        ("MSI", "MAG B650 Tomahawk WiFi", 229.0, "AM5", "ATX", "B650", "DDR5", 4, 192, "5.0", 3, 3, 4),
        ("ASUS", "Prime Z790-P WiFi", 229.0, "LGA1700", "ATX", "Z790", "DDR5", 4, 192, "5.0", 3, 3, 4),
        ("Gigabyte", "Z790 Gaming X AX", 259.0, "LGA1700", "ATX", "Z790", "DDR5", 4, 192, "5.0", 3, 3, 4),
        ("MSI", "PRO Z690-A DDR4", 199.0, "LGA1700", "ATX", "Z690", "DDR4", 4, 128, "5.0", 3, 4, 6),
    ]

    for (b, m, price, socket, form, chipset, rtype, rslots,
         max_ram, pcie_ver, pcie_slots, m2_slots, sata) in motherboards:
        pid = insert_product(conn, "Motherboard", b, m, price)
        cur.execute(
            """
            INSERT INTO motherboard (product_id, socket, form_factor, chipset, ram_type, ram_slots, max_ram, pcie_version, pcie_slots, m2_slots, sata_ports) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (pid, socket, form, chipset, rtype, rslots, max_ram, pcie_ver, pcie_slots, m2_slots, sata),
        )

    rams = [
        # brand, model, price, type, capacity, speed, modules, CL
        ("Corsair", "Vengeance LPX 16GB (2x8) 3200", 49.0, "DDR4", 16, 3200, 2, 16),
        ("Corsair", "Vengeance LPX 32GB (2x16) 3200", 89.0, "DDR4", 32, 3200, 2, 16),
        ("Corsair", "Vengeance RGB Pro 16GB (2x8) 3600", 69.0, "DDR4", 16, 3600, 2, 18),
        ("G.Skill", "Ripjaws V 16GB (2x8) 3200", 49.0, "DDR4", 16, 3200, 2, 16),
        ("G.Skill", "Trident Z RGB 32GB (2x16) 3600", 119.0, "DDR4", 32, 3600, 2, 18),
        ("Kingston", "Fury Beast 16GB (2x8) 3200", 49.0, "DDR4", 16, 3200, 2, 16),
        ("Kingston", "Fury Beast RGB 32GB (2x16) 3600", 109.0, "DDR4", 32, 3600, 2, 18),
        ("Crucial", "Ballistix 16GB (2x8) 3200", 49.0, "DDR4", 16, 3200, 2, 16),
        ("Corsair", "Vengeance 32GB (2x16) 5600", 129.0, "DDR5", 32, 5600, 2, 36),
        ("Corsair", "Vengeance 32GB (2x16) 6000", 149.0, "DDR5", 32, 6000, 2, 36),
        ("Corsair", "Vengeance RGB 32GB (2x16) 6000", 159.0, "DDR5", 32, 6000, 2, 36),
        ("G.Skill", "Trident Z5 32GB (2x16) 6000", 169.0, "DDR5", 32, 6000, 2, 36),
        ("G.Skill", "Ripjaws S5 32GB (2x16) 5600", 139.0, "DDR5", 32, 5600, 2, 36),
        ("Kingston", "Fury Beast 32GB (2x16) 5600", 129.0, "DDR5", 32, 5600, 2, 36),
        ("Kingston", "Fury Beast 64GB (2x32) 5600", 239.0, "DDR5", 64, 5600, 2, 40),
        ("TeamGroup", "T-Force Delta RGB 32GB (2x16) 3600", 99.0, "DDR4", 32, 3600, 2, 18),
        ("TeamGroup", "T-Force Vulcan Z 16GB (2x8) 3200", 39.0, "DDR4", 16, 3200, 2, 16),
        ("Patriot", "Viper Steel 16GB (2x8) 3600", 44.0, "DDR4", 16, 3600, 2, 18),
        ("Patriot", "Viper Venom RGB 32GB (2x16) 6200", 179.0, "DDR5", 32, 6200, 2, 36),
        ("Crucial", "DDR5 32GB (2x16) 5600", 119.0, "DDR5", 32, 5600, 2, 46),
        ("Corsair", "Vengeance LPX 8GB (1x8) 3200", 29.0, "DDR4", 8, 3200, 1, 16),
        ("Corsair", "Vengeance LPX 16GB (1x16) 3200", 39.0, "DDR4", 16, 3200, 1, 16),
        ("Corsair", "Vengeance LPX 32GB (1x32) 3200", 69.0, "DDR4", 32, 3200, 1, 20),
        ("G.Skill", "Ripjaws V 32GB (2x16) 3600", 99.0, "DDR4", 32, 3600, 2, 18),
        ("G.Skill", "Trident Z RGB 16GB (2x8) 3200", 69.0, "DDR4", 16, 3200, 2, 16),
        ("G.Skill", "Trident Z5 64GB (2x32) 6000", 259.0, "DDR5", 64, 6000, 2, 36),
        ("Kingston", "Fury Beast 8GB (1x8) 3200", 25.0, "DDR4", 8, 3200, 1, 16),
        ("Kingston", "Fury Beast 16GB (1x16) 3600", 39.0, "DDR4", 16, 3600, 1, 18),
        ("Kingston", "Fury Beast 32GB (1x32) 6000", 109.0, "DDR5", 32, 6000, 1, 40),
        ("Crucial", "Pro 16GB (1x16) 5200", 49.0, "DDR5", 16, 5200, 1, 40),
        ("Crucial", "Pro 32GB (2x16) 5200", 89.0, "DDR5", 32, 5200, 2, 40),
        ("TeamGroup", "T-Force Delta RGB 64GB (2x32) 5600", 219.0, "DDR5", 64, 5600, 2, 36),
        ("TeamGroup", "T-Force Vulcan Z 32GB (2x16) 3200", 69.0, "DDR4", 32, 3200, 2, 16),
        ("Patriot", "Viper Steel 32GB (2x16) 4000", 129.0, "DDR4", 32, 4000, 2, 19),
        ("Patriot", "Viper Venom 16GB (2x8) 5600", 89.0, "DDR5", 16, 5600, 2, 36),
        ("Corsair", "Dominator Platinum RGB 32GB (2x16) 3600", 149.0, "DDR4", 32, 3600, 2, 18),
        ("Corsair", "Dominator Platinum RGB 32GB (2x16) 6200", 219.0, "DDR5", 32, 6200, 2, 36),
        ("G.Skill", "Trident Z Neo 32GB (4x8) 3600", 189.0, "DDR4", 32, 3600, 4, 18),
        ("G.Skill", "Ripjaws S5 16GB (2x8) 6000", 109.0, "DDR5", 16, 6000, 2, 36),
    ]

    for b, m, price, rtype, cap, speed, mods, cl in rams:
        pid = insert_product(conn, "RAM", b, m, price)
        cur.execute(
            "INSERT INTO ram (product_id, ram_type, capacity_gb, speed_mhz, modules, cas_latency) VALUES (?, ?, ?, ?, ?, ?)", 
            (pid, rtype, cap, speed, mods, cl),
        )

    psus = [
        # brand, model, price, watt, rating, modular(1/0)
        ("Corsair", "RM550x", 99.0, 550, "Gold", 1),
        ("Corsair", "RM650x", 109.0, 650, "Gold", 1),
        ("Corsair", "RM750x", 129.0, 750, "Gold", 1),
        ("Corsair", "RM850x", 149.0, 850, "Gold", 1),
        ("Corsair", "RM1000x", 189.0, 1000, "Gold", 1),
        ("Seasonic", "FOCUS GX-550", 99.0, 550, "Gold", 1),
        ("Seasonic", "FOCUS GX-650", 109.0, 650, "Gold", 1),
        ("Seasonic", "FOCUS GX-750", 129.0, 750, "Gold", 1),
        ("Seasonic", "PRIME TX-850", 219.0, 850, "Titanium", 1),
        ("EVGA", "SuperNOVA 650 G5", 109.0, 650, "Gold", 1),
        ("EVGA", "SuperNOVA 750 G5", 129.0, 750, "Gold", 1),
        ("EVGA", "SuperNOVA 850 G5", 149.0, 850, "Gold", 1),
        ("NZXT", "C650", 109.0, 650, "Gold", 1),
        ("NZXT", "C750", 119.0, 750, "Gold", 1),
        ("Cooler Master", "MWE Gold 650 V2", 89.0, 650, "Gold", 0),
        ("Cooler Master", "MWE Bronze 550", 69.0, 550, "Bronze", 0),
        ("be quiet!", "Pure Power 11 500W", 79.0, 500, "Gold", 0),
        ("be quiet!", "Straight Power 11 750W", 149.0, 750, "Gold", 1),
        ("Thermaltake", "Toughpower GF1 850W", 139.0, 850, "Gold", 1),
        ("Thermaltake", "Smart BX1 650W", 69.0, 650, "Bronze", 0),
        ("Corsair", "RM850x Shift", 169.0, 850, "Gold", 1),
        ("Corsair", "HX1200", 259.0, 1200, "Platinum", 1),
        ("Corsair", "SF600", 139.0, 600, "Gold", 1),
        ("Corsair", "SF750", 169.0, 750, "Gold", 1),
        ("Seasonic", "PRIME PX-1000", 249.0, 1000, "Platinum", 1),
        ("Seasonic", "FOCUS GX-850", 149.0, 850, "Gold", 1),
        ("EVGA", "SuperNOVA 1000 G6", 219.0, 1000, "Gold", 1),
        ("EVGA", "SuperNOVA 1300 G2", 239.0, 1300, "Gold", 1),
        ("be quiet!", "Dark Power 13 850W", 209.0, 850, "Titanium", 1),
        ("be quiet!", "Pure Power 12 M 750W", 129.0, 750, "Gold", 1),
        ("Cooler Master", "V850 Gold V2", 139.0, 850, "Gold", 1),
        ("Cooler Master", "GX III Gold 750", 119.0, 750, "Gold", 1),
        ("Thermaltake", "Toughpower GF3 1000W", 199.0, 1000, "Gold", 1),
        ("Thermaltake", "Toughpower GX2 600W", 79.0, 600, "Gold", 0),
        ("NZXT", "C850 Gold", 139.0, 850, "Gold", 1),
        ("NZXT", "C1200 Gold", 229.0, 1200, "Gold", 1),
        ("SilverStone", "SX700-LPT", 169.0, 700, "Platinum", 1),
        ("SilverStone", "DA850 Gold", 129.0, 850, "Gold", 1),
        ("Fractal Design", "Ion+ 2 Platinum 760W", 149.0, 760, "Platinum", 1),
        ("Fractal Design", "ION Gold 650W", 99.0, 650, "Gold", 1),
    ]

    for b, m, price, watt, rating, modular in psus:
        pid = insert_product(conn, "PSU", b, m, price)
        cur.execute(
            "INSERT INTO psu (product_id, wattage, rating, modular) VALUES (?, ?, ?, ?)", (pid, watt, rating, modular),
        )

    storages = [
        # brand, model, price, type, capacity, interface, read, write
        ("Samsung", "970 EVO Plus 500GB", 59.0, "SSD", 500, "NVMe", 3500, 3200),
        ("Samsung", "970 EVO Plus 1TB", 89.0, "SSD", 1000, "NVMe", 3500, 3300),
        ("Samsung", "980 Pro 1TB", 119.0, "SSD", 1000, "NVMe", 7000, 5000),
        ("Samsung", "990 Pro 2TB", 219.0, "SSD", 2000, "NVMe", 7450, 6900),
        ("WD", "Blue SN570 1TB", 69.0, "SSD", 1000, "NVMe", 3500, 3000),
        ("WD", "Black SN850X 1TB", 129.0, "SSD", 1000, "NVMe", 7300, 6300),
        ("WD", "Black SN850X 2TB", 239.0, "SSD", 2000, "NVMe", 7300, 6600),
        ("Crucial", "MX500 500GB", 49.0, "SSD", 500, "SATA", 560, 510),
        ("Crucial", "MX500 1TB", 69.0, "SSD", 1000, "SATA", 560, 510),
        ("Kingston", "A2000 1TB", 69.0, "SSD", 1000, "NVMe", 2200, 2000),
        ("Kingston", "NV2 1TB", 59.0, "SSD", 1000, "NVMe", 3500, 2800),
        ("Seagate", "Barracuda 1TB 7200RPM", 39.0, "HDD", 1000, "SATA", 210, 190),
        ("Seagate", "Barracuda 2TB 7200RPM", 59.0, "HDD", 2000, "SATA", 220, 200),
        ("Seagate", "IronWolf 4TB NAS", 119.0, "HDD", 4000, "SATA", 210, 190),
        ("Toshiba", "P300 1TB", 35.0, "HDD", 1000, "SATA", 200, 180),
        ("Toshiba", "X300 4TB", 109.0, "HDD", 4000, "SATA", 210, 200),
        ("ADATA", "XPG SX8200 Pro 1TB", 99.0, "SSD", 1000, "NVMe", 3500, 3000),
        ("ADATA", "XPG SX8200 Pro 2TB", 189.0, "SSD", 2000, "NVMe", 3500, 3000),
        ("Samsung", "870 QVO 2TB", 159.0, "SSD", 2000, "SATA", 560, 530),
        ("Crucial", "P5 Plus 1TB", 109.0, "SSD", 1000, "NVMe", 6600, 5000),
        ("Samsung", "990 Pro 1TB", 159.0, "SSD", 1000, "NVMe", 7450, 6900),
        ("Samsung", "980 Pro 2TB", 199.0, "SSD", 2000, "NVMe", 7000, 5100),
        ("WD", "Blue SN850 500GB", 79.0, "SSD", 500, "NVMe", 3400, 3000),
        ("WD", "Blue SN580 1TB", 79.0, "SSD", 1000, "NVMe", 4150, 4150),
        ("WD", "Black SN770 1TB", 99.0, "SSD", 1000, "NVMe", 5150, 4900),
        ("Crucial", "P3 Plus 1TB", 79.0, "SSD", 1000, "NVMe", 5000, 4200),
        ("Crucial", "T700 2TB", 329.0, "SSD", 2000, "NVMe", 12000, 11500),
        ("Kingston", "KC3000 1TB", 109.0, "SSD", 1000, "NVMe", 7000, 6000),
        ("Kingston", "Fury Renegade 2TB", 229.0, "SSD", 2000, "NVMe", 7300, 7000),
        ("Seagate", "FireCuda 530 1TB", 139.0, "SSD", 1000, "NVMe", 7300, 6000),
        ("Seagate", "FireCuda 530 2TB", 259.0, "SSD", 2000, "NVMe", 7300, 6900),
        ("Seagate", "Barracuda 4TB 5400RPM", 79.0, "HDD", 4000, "SATA", 190, 180),
        ("Seagate", "Barracuda 8TB 5400RPM", 159.0, "HDD", 8000, "SATA", 190, 180),
        ("Toshiba", "N300 8TB NAS", 189.0, "HDD", 8000, "SATA", 230, 210),
        ("Toshiba", "X300 10TB", 259.0, "HDD", 10000, "SATA", 250, 230),
        ("Samsung", "870 EVO 1TB", 99.0, "SSD", 1000, "SATA", 560, 530),
        ("Samsung", "870 EVO 4TB", 329.0, "SSD", 4000, "SATA", 560, 530),
        ("ADATA", "Legend 960 1TB", 89.0, "SSD", 1000, "NVMe", 7400, 6800),
        ("ADATA", "SU800 1TB", 79.0, "SSD", 1000, "SATA", 560, 520),
        ("Crucial", "BX500 480GB", 39.0, "SSD", 480, "SATA", 540, 500),
    ]

    for b, m, price, stype, cap, iface, r, w in storages:
        pid = insert_product(conn, "Storage", b, m, price)
        cur.execute(
            "INSERT INTO storage (product_id, storage_type, capacity_gb, interface, reading_speed, writing_speed) VALUES (?, ?, ?, ?, ?, ?)", 
            (pid, stype, cap, iface, r, w),
        )

    cases = [
        # brand, model, price, form_support, max_gpu_len, max_cooler, bays
        ("NZXT", "H510", 79.0, "ATX,mATX,ITX", 381, 165, 2),
        ("NZXT", "H7 Flow", 129.0, "ATX,mATX,ITX", 400, 185, 2),
        ("Corsair", "4000D Airflow", 104.0, "ATX,mATX,ITX", 360, 170, 2),
        ("Corsair", "5000D Airflow", 154.0, "ATX,mATX,ITX", 420, 170, 4),
        ("Corsair", "275R Airflow", 89.0, "ATX,mATX,ITX", 370, 170, 2),
        ("Fractal Design", "Meshify C", 99.0, "ATX,mATX,ITX", 315, 170, 2),
        ("Fractal Design", "Torrent", 189.0, "ATX,mATX,ITX", 423, 188, 2),
        ("Fractal Design", "Pop Air", 89.0, "ATX,mATX,ITX", 405, 170, 4),
        ("Lian Li", "Lancool II Mesh", 109.0, "ATX,mATX,ITX", 384, 176, 4),
        ("Lian Li", "Lancool III", 149.0, "ATX,mATX,ITX", 435, 187, 4),
        ("Lian Li", "O11 Dynamic", 139.0, "ATX,mATX,ITX", 420, 155, 4),
        ("Phanteks", "Eclipse P400A", 89.0, "ATX,mATX,ITX", 420, 160, 3),
        ("Phanteks", "Eclipse G360A", 99.0, "ATX,mATX,ITX", 400, 162, 2),
        ("be quiet!", "Pure Base 500DX", 99.0, "ATX,mATX,ITX", 369, 190, 3),
        ("be quiet!", "Silent Base 802", 179.0, "ATX,mATX,ITX", 432, 185, 7),
        ("Cooler Master", "NR200", 79.0, "ITX", 330, 155, 2),
        ("Cooler Master", "MasterBox TD500 Mesh", 99.0, "ATX,mATX,ITX", 410, 165, 2),
        ("Thermaltake", "Core P3 TG", 129.0, "ATX,mATX,ITX", 450, 180, 2),
        ("Thermaltake", "View 51 TG", 199.0, "E-ATX,ATX,mATX", 440, 175, 4),
        ("Fractal Design", "Define 7 Compact", 119.0, "ATX,mATX,ITX", 360, 169, 3),
        ("NZXT", "H5 Flow", 109.0, "ATX,mATX,ITX", 365, 165, 2),
        ("NZXT", "H9 Flow", 159.0, "ATX,mATX,ITX", 435, 165, 2),
        ("Corsair", "iCUE 4000X RGB", 129.0, "ATX,mATX,ITX", 360, 170, 2),
        ("Corsair", "iCUE 5000X RGB", 189.0, "ATX,mATX,ITX", 420, 170, 4),
        ("Corsair", "2000D Airflow", 109.0, "ITX", 355, 165, 2),
        ("Lian Li", "O11 Dynamic EVO", 169.0, "ATX,mATX,ITX", 426, 167, 4),
        ("Lian Li", "O11D Mini", 129.0, "ATX,mATX,ITX", 395, 170, 3),
        ("Lian Li", "PC-O11 Air Mini", 139.0, "ATX,mATX,ITX", 362, 170, 3),
        ("Fractal Design", "North", 149.0, "ATX,mATX,ITX", 355, 170, 3),
        ("Fractal Design", "Pop Mini Air", 89.0, "mATX,ITX", 365, 170, 4),
        ("Phanteks", "Enthoo Pro 2", 159.0, "E-ATX,ATX,mATX,ITX", 503, 185, 8),
        ("Phanteks", "NV7", 219.0, "E-ATX,ATX,mATX,ITX", 420, 185, 6),
        ("be quiet!", "Pure Base 500", 89.0, "ATX,mATX,ITX", 369, 190, 3),
        ("be quiet!", "Shadow Base 800 FX", 199.0, "ATX,mATX,ITX", 380, 180, 4),
        ("Cooler Master", "HAF 700", 249.0, "E-ATX,ATX,mATX,ITX", 490, 185, 6),
        ("Cooler Master", "MasterBox NR400", 69.0, "mATX,ITX", 346, 166, 2),
        ("Thermaltake", "Divider 200 TG", 99.0, "mATX,ITX", 340, 185, 2),
        ("Thermaltake", "Tower 200", 139.0, "ITX", 380, 200, 2),
        ("SilverStone", "FTZ01", 119.0, "ITX", 330, 83, 2),
        ("SilverStone", "PS15", 59.0, "mATX,ITX", 314, 165, 2),
    ]

    for b, m, price, ff, max_gpu, max_cooler, bays in cases:
        pid = insert_product(conn, "Case", b, m, price)
        cur.execute(
            "INSERT INTO pc_case (product_id, form_factor_support, max_gpu_length_mm, max_cooler_height_mm, drive_bays) VALUES (?, ?, ?, ?, ?)", 
            (pid, ff, max_gpu, max_cooler, bays),
        )

    coolers = [
        # brand, model, price, type, fan_count, rad_size, max_tdp, height
        ("Noctua", "NH-D15", 99.0, "Air", 2, 0, 250, 165),
        ("Noctua", "NH-U12S Redux", 49.0, "Air", 1, 0, 180, 158),
        ("be quiet!", "Dark Rock Pro 4", 89.0, "Air", 2, 0, 250, 162),
        ("be quiet!", "Pure Rock 2", 39.0, "Air", 1, 0, 150, 155),
        ("Cooler Master", "Hyper 212 Black Edition", 39.0, "Air", 1, 0, 150, 158),
        ("Cooler Master", "MA612 Stealth", 69.0, "Air", 2, 0, 210, 158),
        ("Deepcool", "AK620", 69.0, "Air", 2, 0, 260, 160),
        ("Scythe", "Mugen 5 Rev.B", 59.0, "Air", 1, 0, 200, 154),
        ("Corsair", "H100i Elite Capellix", 149.0, "Liquid", 2, 240, 250, 0),
        ("Corsair", "H150i Elite Capellix", 179.0, "Liquid", 3, 360, 280, 0),
        ("Corsair", "H60x", 79.0, "Liquid", 1, 120, 150, 0),
        ("NZXT", "Kraken X53", 139.0, "Liquid", 2, 240, 250, 0),
        ("NZXT", "Kraken X63", 159.0, "Liquid", 2, 280, 280, 0),
        ("NZXT", "Kraken X73", 189.0, "Liquid", 3, 360, 300, 0),
        ("Arctic", "Liquid Freezer II 240", 99.0, "Liquid", 2, 240, 250, 0),
        ("Arctic", "Liquid Freezer II 360", 119.0, "Liquid", 3, 360, 300, 0),
        ("Deepcool", "LT520", 99.0, "Liquid", 2, 240, 260, 0),
        ("Deepcool", "LT720", 129.0, "Liquid", 3, 360, 300, 0),
        ("Lian Li", "Galahad 240", 119.0, "Liquid", 2, 240, 250, 0),
        ("Lian Li", "Galahad 360", 139.0, "Liquid", 3, 360, 300, 0),
        ("Noctua", "NH-U14S", 79.0, "Air", 1, 0, 220, 165),
        ("Noctua", "NH-D12L", 89.0, "Air", 2, 0, 210, 145),
        ("be quiet!", "Dark Rock 4", 74.0, "Air", 1, 0, 200, 159),
        ("be quiet!", "Pure Rock Slim 2", 29.0, "Air", 1, 0, 130, 135),
        ("Cooler Master", "Hyper 212 Halo Black", 44.0, "Air", 1, 0, 150, 157),
        ("Cooler Master", "MasterAir MA410P", 49.0, "Air", 1, 0, 180, 158),
        ("Scythe", "Fuma 2 Rev.B", 69.0, "Air", 2, 0, 230, 155),
        ("Thermalright", "Peerless Assassin 120 SE", 39.0, "Air", 2, 0, 250, 157),
        ("Corsair", "iCUE H100i RGB Elite", 159.0, "Liquid", 2, 240, 250, 0),
        ("Corsair", "iCUE H170i Elite", 219.0, "Liquid", 3, 420, 300, 0),
        ("NZXT", "Kraken 240", 159.0, "Liquid", 2, 240, 250, 0),
        ("NZXT", "Kraken 360", 199.0, "Liquid", 3, 360, 300, 0),
        ("Arctic", "Freezer 34 eSports Duo", 49.0, "Air", 2, 0, 210, 157),
        ("Arctic", "Liquid Freezer II 280", 109.0, "Liquid", 2, 280, 260, 0),
        ("Deepcool", "AG400", 29.0, "Air", 1, 0, 150, 150),
        ("Deepcool", "AG620", 59.0, "Air", 2, 0, 220, 160),
        ("Lian Li", "Galahad II Trinity 360", 169.0, "Liquid", 3, 360, 300, 0),
        ("Lian Li", "Galahad II LCD 280", 199.0, "Liquid", 2, 280, 280, 0),
        ("EK", "AIO 240 D-RGB", 169.0, "Liquid", 2, 240, 260, 0),
        ("EK", "AIO 360 D-RGB", 209.0, "Liquid", 3, 360, 300, 0),
    ]

    for b, m, price, c_type, fans, rad, max_tdp, h in coolers:
        pid = insert_product(conn, "Cooling", b, m, price)
        cur.execute(
            "INSERT INTO cooling (product_id, cooler_type, fan_count, radiator_size_mm, max_tdp, height_mm) VALUES (?, ?, ?, ?, ?, ?)", (pid, c_type, fans, rad, max_tdp, h),
        )

    conn.commit()