package com.harunkaplan.minikhamster

import android.content.Context
import android.graphics.*
import android.view.MotionEvent
import android.view.View
import android.widget.PopupMenu
import kotlin.math.sin

class HamsterPetView(context: Context) : View(context) {
    var onPositionChanged: ((Int) -> Unit)? = null
    var onStopRequested: (() -> Unit)? = null
    private val paint = Paint(Paint.ANTI_ALIAS_FLAG)
    private var frame = 0
    private var fedUntil = 0
    private var hungry = false
    private var lastFeed = System.currentTimeMillis()
    private var direction = 1
    private var dragX = 0f
    private val density = resources.displayMetrics.density

    private val fur = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        shader = RadialGradient(75f, 70f, 90f, intArrayOf(Color.rgb(255,224,178), Color.rgb(202,137,79), Color.rgb(132,77,43)), null, Shader.TileMode.CLAMP)
    }
    private val cream = Paint(Paint.ANTI_ALIAS_FLAG).apply { color = Color.rgb(255,244,222) }
    private val pink = Paint(Paint.ANTI_ALIAS_FLAG).apply { color = Color.rgb(239,157,153) }
    private val dark = Paint(Paint.ANTI_ALIAS_FLAG).apply { color = Color.rgb(48,30,25) }
    private val white = Paint(Paint.ANTI_ALIAS_FLAG).apply { color = Color.WHITE }

    init {
        post(object : Runnable {
            override fun run() {
                frame++
                if (!hungry && System.currentTimeMillis() - lastFeed > 30 * 60 * 1000L) hungry = true
                invalidate()
                postDelayed(this, 55)
            }
        })
    }

    override fun onDraw(canvas: Canvas) {
        super.onDraw(canvas)
        val save = canvas.save()
        canvas.scale(width / 150f, height / 160f)
        val bob = if (hungry) kotlin.math.abs(sin(frame * .28)) * 3f else sin(frame * .18) * 2.2f
        canvas.translate(0f, bob)
        // Body and head are separate forms to allow a small breathing motion.
        canvas.drawOval(20f, 74f, 132f, 151f, fur)
        canvas.drawCircle(75f, 72f, 53f, fur)
        canvas.drawCircle(34f, 37f, 22f, fur)
        canvas.drawCircle(116f, 37f, 22f, fur)
        canvas.drawCircle(34f, 38f, 13f, pink)
        canvas.drawCircle(116f, 38f, 13f, pink)
        canvas.drawOval(39f, 66f, 111f, 132f, cream)
        canvas.drawOval(42f, 77f, 60f, 88f, pink)
        canvas.drawOval(90f, 77f, 108f, 88f, pink)
        val blink = frame % 105 in 0..2
        if (blink) {
            paint.style = Paint.Style.STROKE; paint.strokeWidth = 3f
            canvas.drawLine(52f, 61f, 64f, 61f, dark)
            canvas.drawLine(86f, 61f, 98f, 61f, dark)
            paint.style = Paint.Style.FILL
        } else {
            canvas.drawOval(53f, 53f, 64f, 70f, dark)
            canvas.drawOval(86f, 53f, 97f, 70f, dark)
            canvas.drawCircle(56f, 57f, 3f, white); canvas.drawCircle(89f, 57f, 3f, white)
        }
        canvas.drawOval(70f, 76f, 80f, 84f, pink)
        paint.style = Paint.Style.STROKE; paint.strokeWidth = 2.5f
        canvas.drawArc(66f, 81f, 75f, 92f, 0f, 90f, false, dark)
        canvas.drawArc(75f, 81f, 84f, 92f, 90f, 90f, false, dark)
        paint.style = Paint.Style.FILL
        // Alternating feet and lifted paw during hunger alert.
        val step = sin(frame * .35).toFloat() * 5f
        canvas.drawOval(35f, 135f + step, 67f, 151f + step, cream)
        canvas.drawOval(83f, 135f - step, 115f, 151f - step, cream)
        val pawLift = if (hungry) kotlin.math.abs(sin(frame * .3)).toFloat() * 24f else 0f
        canvas.drawOval(96f, 105f - pawLift, 123f, 125f - pawLift, cream)
        // Small whiskers and nose detail.
        paint.style = Paint.Style.STROKE; paint.strokeWidth = 1.5f
        canvas.drawLine(45f, 88f, 25f, 84f, dark); canvas.drawLine(45f, 94f, 25f, 96f, dark)
        canvas.drawLine(105f, 88f, 125f, 84f, dark); canvas.drawLine(105f, 94f, 125f, 96f, dark)
        paint.style = Paint.Style.FILL
        if (hungry) {
            paint.textSize = 12f; paint.color = Color.rgb(110,65,35)
            canvas.drawText("Acıktım!", 49f, 18f, paint)
        }
        canvas.restoreToCount(save)
    }

    override fun onTouchEvent(event: MotionEvent): Boolean {
        when (event.action) {
            MotionEvent.ACTION_DOWN -> { dragX = event.rawX; return true }
            MotionEvent.ACTION_MOVE -> {
                val dx = ((event.rawX - dragX) / density).toInt()
                if (kotlin.math.abs(dx) > 1) { onPositionChanged?.invoke(dx); dragX = event.rawX }
                return true
            }
            MotionEvent.ACTION_UP -> { showMenu(); return true }
        }
        return true
    }

    private fun showMenu() {
        val menu = PopupMenu(context, this)
        menu.menu.add("🥕 Havuç ile besle").setOnMenuItemClickListener { feed(); true }
        menu.menu.add("🥬 Marul ile besle").setOnMenuItemClickListener { feed(); true }
        menu.menu.add("🌻 Ay çekirdeği").setOnMenuItemClickListener { feed(); true }
        menu.menu.add("🎩 Şapka tak").setOnMenuItemClickListener { invalidate(); true }
        menu.menu.add("🛑 Hamsterı durdur").setOnMenuItemClickListener { onStopRequested?.invoke(); true }
        menu.show()
    }

    private fun feed() {
        hungry = false; lastFeed = System.currentTimeMillis(); fedUntil = frame + 80; invalidate()
    }
}
