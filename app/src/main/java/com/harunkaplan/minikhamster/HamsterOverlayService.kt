package com.harunkaplan.minikhamster

import android.app.*
import android.content.Context
import android.content.Intent
import android.graphics.PixelFormat
import android.os.Build
import android.os.IBinder
import android.provider.Settings
import android.view.Gravity
import android.view.WindowManager

class HamsterOverlayService : Service() {
    private lateinit var windowManager: WindowManager
    private var petView: HamsterPetView? = null
    private val channelId = "hamster_pet"

    override fun onCreate() {
        super.onCreate()
        createNotification()
        if (!Settings.canDrawOverlays(this)) { stopSelf(); return }
        windowManager = getSystemService(Context.WINDOW_SERVICE) as WindowManager
        petView = HamsterPetView(this)
        val type = if (Build.VERSION.SDK_INT >= 26)
            WindowManager.LayoutParams.TYPE_APPLICATION_OVERLAY
        else @Suppress("DEPRECATION") WindowManager.LayoutParams.TYPE_PHONE
        val params = WindowManager.LayoutParams(
            dp(150), dp(160), type,
            WindowManager.LayoutParams.FLAG_NOT_FOCUSABLE or WindowManager.LayoutParams.FLAG_LAYOUT_IN_SCREEN,
            PixelFormat.TRANSLUCENT
        ).apply { gravity = Gravity.BOTTOM or Gravity.START; x = dp(20); y = dp(18) }
        windowManager.addView(petView, params)
        petView?.onPositionChanged = { dx ->
            params.x = (params.x + dx).coerceAtLeast(0)
            windowManager.updateViewLayout(petView, params)
        }
        petView?.onStopRequested = { stopSelf() }
    }

    private fun dp(v: Int) = (v * resources.displayMetrics.density).toInt()

    private fun createNotification() {
        if (Build.VERSION.SDK_INT >= 26) {
            val channel = NotificationChannel(channelId, "Minik Hamster", NotificationManager.IMPORTANCE_LOW)
            getSystemService(NotificationManager::class.java).createNotificationChannel(channel)
        }
        val notification = Notification.Builder(this, if (Build.VERSION.SDK_INT >= 26) channelId else "")
            .setSmallIcon(android.R.drawable.ic_dialog_info)
            .setContentTitle("Minik Hamster çalışıyor")
            .setContentText("Hamster ekranda seninle.")
            .setOngoing(true).build()
        startForeground(7, notification)
    }

    override fun onDestroy() {
        petView?.let { windowManager.removeView(it) }
        petView = null
        super.onDestroy()
    }
    override fun onBind(intent: Intent?): IBinder? = null
}
