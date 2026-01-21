import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QPushButton, QVBoxLayout, QHBoxLayout,
    QFrame, QGraphicsOpacityEffect, QSizePolicy
)
from PyQt5.QtCore import (
    QPropertyAnimation, QRect, QEasingCurve, QPoint,
    QParallelAnimationGroup, QSequentialAnimationGroup,
    QPauseAnimation, QVariantAnimation, QTimeLine
)


class AnimationDemo(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PyQt5 Animations Demo")
        self.resize(900, 600)

        # ────────── MAIN LAYOUT (2 COLUMNS) ──────────
        main_layout = QHBoxLayout(self)

        # LEFT COLUMN (Buttons)
        button_layout = QVBoxLayout()
        button_layout.setSpacing(10)

        # RIGHT COLUMN (Stage)
        self.stage = QFrame()
        self.stage.setStyleSheet("background:#f4f6f8; border:1px solid #ccc;")
        self.stage.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        stage_layout = QVBoxLayout(self.stage)
        stage_layout.setAlignment(Qt.AlignCenter)

        # Animated box
        self.box = QFrame()
        self.box.setFixedSize(120, 120)
        self.box.setStyleSheet("background:#54B435; border-radius:16px;")
        stage_layout.addWidget(self.box)

        # Opacity effect
        self.opacity = QGraphicsOpacityEffect(self.box)
        self.box.setGraphicsEffect(self.opacity)
        self.opacity.setOpacity(1.0)

        # Buttons
        button_layout.addWidget(self.btn("Property Animation", self.property_anim))
        button_layout.addWidget(self.btn("Fade Animation", self.fade_anim))
        button_layout.addWidget(self.btn("Parallel Animation", self.parallel_anim))
        button_layout.addWidget(self.btn("Sequential Animation", self.sequential_anim))
        button_layout.addWidget(self.btn("Pause Animation", self.pause_anim))
        button_layout.addWidget(self.btn("Easing Curve", self.easing_anim))
        button_layout.addWidget(self.btn("QVariant Animation", self.variant_anim))
        button_layout.addWidget(self.btn("QTimeLine (Legacy)", self.timeline_anim))
        button_layout.addStretch()

        # Add columns
        main_layout.addLayout(button_layout, 1)
        main_layout.addWidget(self.stage, 3)

    def btn(self, text, slot):
        b = QPushButton(text)
        b.clicked.connect(slot)
        return b

    # ────────── ANIMATIONS ──────────

    def property_anim(self):
        self.anim = QPropertyAnimation(self.box, b"geometry")
        self.anim.setDuration(500)
        self.anim.setStartValue(QRect(50, 50, 120, 120))
        self.anim.setEndValue(QRect(300, 200, 120, 120))
        self.anim.start()

    def fade_anim(self):
        self.fade = QPropertyAnimation(self.opacity, b"opacity")
        self.fade.setDuration(400)
        self.fade.setStartValue(0.2)
        self.fade.setEndValue(1.0)
        self.fade.start()

    def parallel_anim(self):
        slide = QPropertyAnimation(self.box, b"pos")
        slide.setEndValue(QPoint(300, 200))

        fade = QPropertyAnimation(self.opacity, b"opacity")
        fade.setEndValue(0.4)

        self.group = QParallelAnimationGroup()
        self.group.addAnimation(slide)
        self.group.addAnimation(fade)
        self.group.start()

    def sequential_anim(self):
        a1 = QPropertyAnimation(self.box, b"pos")
        a1.setEndValue(QPoint(300, 200))

        a2 = QPropertyAnimation(self.box, b"pos")
        a2.setEndValue(QPoint(50, 50))

        self.seq = QSequentialAnimationGroup()
        self.seq.addAnimation(a1)
        self.seq.addAnimation(a2)
        self.seq.start()

    def pause_anim(self):
        slide = QPropertyAnimation(self.box, b"pos")
        slide.setEndValue(QPoint(300, 200))

        pause = QPauseAnimation(400)

        back = QPropertyAnimation(self.box, b"pos")
        back.setEndValue(QPoint(50, 50))

        self.seq = QSequentialAnimationGroup()
        self.seq.addAnimation(slide)
        self.seq.addAnimation(pause)
        self.seq.addAnimation(back)
        self.seq.start()

    def easing_anim(self):
        self.anim = QPropertyAnimation(self.box, b"pos")
        self.anim.setDuration(700)
        self.anim.setEasingCurve(QEasingCurve.OutBounce)
        self.anim.setEndValue(QPoint(300, 200))
        self.anim.start()

    def variant_anim(self):
        self.var = QVariantAnimation()
        self.var.setStartValue(0)
        self.var.setEndValue(255)
        self.var.valueChanged.connect(
            lambda v: self.box.setStyleSheet(
                f"background: rgb({v}, 180, 80); border-radius:16px;"
            )
        )
        self.var.start()

    def timeline_anim(self):
        self.timeline = QTimeLine(1000)
        self.timeline.frameChanged.connect(
            lambda f: self.box.move(50 + f * 2, 50)
        )
        self.timeline.start()


if __name__ == "__main__":
    from PyQt5.QtCore import Qt

    app = QApplication(sys.argv)
    w = AnimationDemo()
    w.show()
    sys.exit(app.exec_())
