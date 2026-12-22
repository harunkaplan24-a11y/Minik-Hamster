plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}
android {
    namespace = "com.harunkaplan.minikhamster"
    compileSdk = 35
    defaultConfig {
        applicationId = "com.harunkaplan.minikhamster"
        minSdk = 26
        targetSdk = 35
        versionCode = 1
        versionName = "1.0"
    }
}
