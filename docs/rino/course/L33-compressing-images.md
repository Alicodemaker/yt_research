Rino de Boer's course, lesson 33: Compressing images. Saved with permission stated by the user; names of students removed.

<b>Compressing images</b>

```yaml
Hello and welcome back to another episode. In this episode, we're going to talk about compressing images. This is probably the easiest way to speed up a website and also the easiest way to slow down a website if you don't have a solution for it. Your whole website can have the most perfect code but if you have big images your website will be slow no matter what.

And I know that some of you are thinking, WordPress already resizes images for us. And yes, this is true. When you upload a huge image to WordPress, it already strings it to 2,560 pixels max. But resizing is not enough.

Compression is actually the thing that makes the biggest difference. And yes, it's also true that our website right now is probably already fast because we have done everything through Pencilino and Pencilino already has instructions in there to resize and compress images. But we do need a solution for when our clients start uploading images. Or we upload an image in a media library and then it doesn't automatically run through Pencilino, right?

You need some kind of set and forget thing, and you also need to understand that the format matters because there are differences. So let's first talk about the formats. The formats that everybody know is PNG and JPEG. But on websites we don't even have to use PNG and JPEG anymore because we have WebP and that is basically the best of both worlds.

It is super small or it can be super small. It supports transparency, it works in every modern browser, and it can be photos and graphics. So if you go to your media library right now, on our website and you click on an image, you will probably see that all of your images are already WebP. And that is because I have programmed Pencilino to do that.

Here this is quite a big image, 1400 pixels by a thousand but it's only 160 kilobyte. And as you can see right here, I don't know if you can see it in the video but it's still very sharp. And so there are many compression plugins on WordPress. If you would search for compression, you are going to find, well, also code compression, but you will find stuff like Smush, which is image compression, or TinyPNG.

Imagify. Elementor also has an image compression with a very good rating. I don't know what happened there. And I have tried many of these compression plugins and I never was fully satisfied because almost all of these plugins they're trying to sell you into their pro version.

They're basically trying to say like, hey, if you want basic compression then that is free. But if you want a pro compression, then you have to pay. And so these plugins, they often have like upsells and it gets annoying or they're asking for reviews or and it makes sense because it's a commercial product for them. But I got a little bit tired of it and so I made my own compression plugin.

Yes, completely for free. And this is possible because I use the technique that actually compresses in your browser. So to give credit to some of these other plugins, some of these plugins, they basically compress the images on their server and that has some benefits, but it's not really needed. And so I built my own compressor plugins.

Yes guys and it's already available on the WordPress repo. So if you click on this link you will go to the WordPress repo. It is super new. Nobody has installed it yet.

And again, you don't have to do this. You can keep using your compression plugin that you already like. But hey, why don't you try this version? There's no pro version.

There is nothing annoying. It is super, super clean. Compressino. Let's install it on Larkline and then I will show you how it works.

So once you install it you get this option here and then it just shows you a preview. I try to make it super easy so that anybody can understand. There's just a slide in here. You can decide if you want to maintain most of the quality or that you want to compress it really hard.

And then here on the right you see the results. Okay, so this is the original and then here you see the results. So if you put the quality really low that at some point it becomes quite unsharp. But then the compression is really hard.

The valve will be 96% smaller. So I do recommend to put it somewhere in the middle. Then you almost see no difference. You do see a little bit of a difference, but not that much.

It's already a zoomed in image, so I'm just going to put it at 50%. And then there's an option over here to keep the originals and images that are already WebP are not compressed a second time that's also on by default, then you can just save the settings. And if you have a website with a whole bunch of uncompressed images, it will show up here at the bottom and then you can bulk Compress. So the moment you install this plugin, every image that your clients will upload to the media library will automatically be compressed.

It's really simple. So let's test it Let's add a media file. I have downloaded this image from Unsplash. This one is very big and sharp.

It is 3.7 megabytes and it's 5000 by 4000 pixels. So let's upload it and now it's doing the compression live. Okay, so that took about five seconds and now look at that, the image is automatically resized by WordPress and is now 400 kilobyte. So that is around 80 percent and you can also see that over here.

So if you install Compressino, then when you are inside of an image, you can see Compressino compressed from this to this, which is around 80% smaller. And then you can restore the original if you want. So now if you go to Compressino you can also see that in total on this side we have saved 2.7 megabytes because I just converted one image. And to make sure that your server doesn't get too big by all of these old images, I've also built in a clean up originals so that you can throw away all of the originals after a while to make sure that your server stays clean.

So yeah guys, if you have any ideas or suggestions for Compressino then please let me know. For now I have installed Compressino, I chose the quality is 50% and I clicked on save and... then you're good to go. Lastly, I do want to say that you can also use AI in order to compress and resize everything. You could just ask Claude to go in there and optimize it.

But again, this is nice because it's set and forget even when your client uploads something big. It's handled automatically, it's converted to WebP. You don't have to think about it. That's what I wanted.

That's why I made this plugin. Okay, I'll see you in the next episode.
```
