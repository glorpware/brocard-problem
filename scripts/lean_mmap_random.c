#define _GNU_SOURCE
#include <errno.h>
#include <stdio.h>
#include <string.h>
#include <sys/mman.h>
#include <sys/syscall.h>
#include <unistd.h>

/* Preserve mmap's Linux syscall semantics. For immutable Lean import objects,
   suppress speculative read-ahead; no bytes, flags, addresses, or results change. */
void *mmap(void *address, size_t length, int protection, int flags,
           int descriptor, off_t offset) {
    void *result = (void *)syscall(SYS_mmap, address, length, protection,
                                  flags, descriptor, offset);
    if (result != MAP_FAILED && descriptor >= 0 && protection == PROT_READ) {
        int saved_errno = errno;
        char descriptor_path[64];
        char target[4096];
        int written = snprintf(descriptor_path, sizeof(descriptor_path),
                               "/proc/self/fd/%d", descriptor);
        if (written > 0 && (size_t)written < sizeof(descriptor_path)) {
            ssize_t count = readlink(descriptor_path, target, sizeof(target));
            if (count >= 6 && memcmp(target + count - 6, ".olean", 6) == 0)
                (void)madvise(result, length, MADV_RANDOM);
        }
        errno = saved_errno;
    }
    return result;
}
