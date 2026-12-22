plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
    id("org.jetbrains.kotlin.plugin.compose")
    id("io.sentry.android.gradle")
}

// Sobe o mapping.txt (R8) para o Sentry só quando o token existe (CI com o secret SENTRY_AUTH_TOKEN).
val sentryToken = System.getenv("SENTRY_AUTH_TOKEN")
sentry {
    org.set("erick-ge")
    projectName.set("paises-do-mundo")
    url.set("https://de.sentry.io/")
    autoUploadProguardMapping.set(!sentryToken.isNullOrEmpty())
    uploadNativeSymbols.set(false)
    includeSourceContext.set(false)
    autoInstallation.enabled.set(false)
    tracingInstrumentation.enabled.set(false)
    includeDependenciesReport.set(false)
}

val buildNumber = (System.getenv("BUILD_NUMBER") ?: "1").toInt()

android {
    namespace = "br.erick.paises"
    compileSdk = 35

    defaultConfig {
        applicationId = "br.erick.paises"
        applicationIdSuffix = ".teste" // versão de teste instala ao lado do app normal
        minSdk = 26
        targetSdk = 35
        versionCode = 10000 + buildNumber   // above the local test builds once installed on the phone (up to 9003), so the CI APK installs over them
        versionName = "1.0.$buildNumber"
    }

    signingConfigs {
        // Fixed key kept in the repo so every build can update the installed app.
        create("app") {
            storeFile = file("app.keystore")
            storePassword = "paisesdomundo"
            keyAlias = "paises"
            keyPassword = "paisesdomundo"
        }
    }

    buildTypes {
        release {
            isMinifyEnabled = true
            isShrinkResources = true
            proguardFiles(getDefaultProguardFile("proguard-android-optimize.txt"), "proguard-rules.pro")
            signingConfig = signingConfigs.getByName("app")
        }
        debug {
            signingConfig = signingConfigs.getByName("app")
        }
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    kotlinOptions {
        jvmTarget = "17"
    }
    buildFeatures {
        compose = true
    }
}

dependencies {
    val composeBom = platform("androidx.compose:compose-bom:2024.12.01")
    implementation(composeBom)
    implementation("androidx.core:core-ktx:1.15.0")
    implementation("androidx.activity:activity-compose:1.9.3")
    implementation("androidx.lifecycle:lifecycle-runtime-ktx:2.8.7")
    implementation("androidx.lifecycle:lifecycle-runtime-compose:2.8.7")
    implementation("androidx.compose.ui:ui")
    implementation("androidx.compose.foundation:foundation")
    implementation("androidx.compose.material3:material3")
    implementation("io.sentry:sentry-android:8.69.0")
}
