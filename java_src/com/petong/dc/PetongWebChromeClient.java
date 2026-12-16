package com.petong.dc;

import android.app.Activity;
import android.content.Intent;
import android.net.Uri;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebView;
import org.kivy.android.PythonActivity;

public class PetongWebChromeClient extends WebChromeClient {
    public static ValueCallback<Uri[]> mUploadMessage;
    public static final int FILECHOOSER_RESULTCODE = 9195;

    @Override
    public boolean onShowFileChooser(WebView webView, ValueCallback<Uri[]> filePathCallback, FileChooserParams fileChooserParams) {
        if (mUploadMessage != null) {
            mUploadMessage.onReceiveValue(null);
            mUploadMessage = null;
        }
        mUploadMessage = filePathCallback;
        try {
            Activity act = PythonActivity.mActivity;
            Intent intent = new Intent(Intent.ACTION_GET_CONTENT);
            intent.addCategory(Intent.CATEGORY_OPENABLE);
            intent.setType("*/*");
            act.startActivityForResult(Intent.createChooser(intent, "Pilih File Backup (.ZIP)"), FILECHOOSER_RESULTCODE);
            return true;
        } catch (Exception e) {
            mUploadMessage = null;
            return false;
        }
    }
}
