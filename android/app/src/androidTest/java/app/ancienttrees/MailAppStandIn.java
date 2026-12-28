package app.ancienttrees;

import android.app.Activity;
import android.content.Intent;
import android.os.Bundle;

/** A mail app for OneWindowWalk. Java, because the test package carries no Kotlin of its own. */
public class MailAppStandIn extends Activity {
    @Override protected void onCreate(Bundle state) {
        super.onCreate(state);
        if (state != null) return;
        // No FLAG_ACTIVITY_NEW_TASK, as mail apps do it: the link lands in this window.
        startActivity(new Intent(Intent.ACTION_VIEW, getIntent().getData())
            .setClassName("app.ancienttrees.map", "app.ancienttrees.MainActivity"));
        // Some close themselves the moment the link is away.
        if (getIntent().getBooleanExtra("closes", false)) finish();
    }

    /** Gone once something stands over it, so no later walk meets it. */
    @Override protected void onStop() {
        super.onStop();
        finish();
    }
}
