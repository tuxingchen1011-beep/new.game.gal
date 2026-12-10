init -10:

    # ===== 统一兜底：任何正常站位都必须是不透明 =====

    transform sp_left:
        xalign 0.20
        yalign 1.0
        alpha 1.0

    transform sp_center:
        xalign 0.50
        yalign 1.0
        alpha 1.0

    transform sp_right:
        xalign 0.80
        yalign 1.0
        alpha 1.0


    # ===== 统一登场：可以淡入，但终点必须写死 alpha 1.0 =====

    transform sp_left_in:
        xalign 0.20
        yalign 1.0
        alpha 0.0
        linear 0.18 alpha 1.0
        alpha 1.0

    transform sp_center_in:
        xalign 0.50
        yalign 1.0
        alpha 0.0
        linear 0.18 alpha 1.0
        alpha 1.0

    transform sp_right_in:
        xalign 0.80
        yalign 1.0
        alpha 0.0
        linear 0.18 alpha 1.0
        alpha 1.0


    # ===== 统一移动：换位置时也强制保持不透明 =====

    transform sp_left_move:
        xalign 0.20
        yalign 1.0
        alpha 1.0
        ease 0.15 xalign 0.20
        alpha 1.0

    transform sp_center_move:
        xalign 0.50
        yalign 1.0
        alpha 1.0
        ease 0.15 xalign 0.50
        alpha 1.0

    transform sp_right_move:
        xalign 0.80
        yalign 1.0
        alpha 1.0
        ease 0.15 xalign 0.80
        alpha 1.0


    # ===== 最后的保险：强制重置透明度 =====

    transform sp_reset:
        alpha 1.0